#!/usr/bin/env python3
"""
echo_sync.py — verify & snapshot helper for Echo-Lite

Goals:
- avoid false "OK" by doing ledger verification in Python (no stderr traps)
- keep CANON immutable (create a new snapshot instead of mutating)
- produce a stable PACK_FINGERPRINT = sha256(LEDGER__sha256.txt)

Usage examples:

  # verify WORK snapshot ledger + CANON ledger
  python3 tools/tools/echo_sync.py verify \
      --work-ledger ~/ECHO_CLEANROOM/STATE/LOCAL_STATE_LEDGER__WORK__YYYY.txt \
      --work-root   ~/ECHO_CLEANROOM/WORK \
      --canon-dir   ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__YYYY/ \
      --evidence-ledger ~/Downloads/ECHO_EVIDENCE_LEDGER__sha256__2026-01-28.txt

  # create a new CANON snapshot, copying drop files in
  python3 tools/tools/echo_sync.py snapshot \
      --canon-dir ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__YYYY/ \
      --out-dir   ~/ECHO_CLEANROOM/CANON/ECHO_CHANNEL__CANON__SNAPSHOT__YYYY/ \
      --drop ~/ECHO_CLEANROOM/STATE/LOCAL_STATE_LEDGER__WORK__YYYY.txt \
      --drop ~/Downloads/ECHO_EVIDENCE_LEDGER__sha256__2026-01-28.txt

Notes:
- This tool does not require gpg. If you use detached signatures, verify separately with gpg.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import sys
from typing import Iterable, Tuple


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_ledger_lines(ledger_path: Path) -> Iterable[Tuple[str, str, int]]:
    """Yield (want_hash, rel_path, line_no).

    Ledger format is sha256sum-compatible:
        <64hex><space><space|*><path>

    We avoid split() because <path> may contain spaces.
    """
    for line_no, line in enumerate(ledger_path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        raw = line.rstrip("\n")

        # Fast path: strict sha256sum layout (supports spaces in filenames).
        if len(raw) >= 66 and raw[64] == " ":
            want = raw[:64]
            marker = raw[65]
            if all(c in "0123456789abcdefABCDEF" for c in want) and marker in (" ", "*"):
                rel = raw[66:]
                if rel:
                    yield want, rel, line_no
                continue

        # Fallback for non-standard lines.
        parts = raw.split(maxsplit=1)
        if len(parts) >= 2:
            yield parts[0].strip(), parts[1], line_no


def verify_ledger(root: Path, ledger_path: Path, quiet_ok: bool = False) -> int:
    root = root.resolve()
    ledger_path = ledger_path.resolve()
    if not ledger_path.exists():
        print(f"ERROR: ledger not found: {ledger_path}", file=sys.stderr)
        return 2

    bad = 0
    total = 0
    for want, rel, line_no in iter_ledger_lines(ledger_path):
        total += 1
        p = root / rel
        if not p.exists():
            bad += 1
            print(f"MISSING: {rel} (line {line_no})")
            continue
        got = sha256_file(p)
        if got.lower() != want.lower():
            bad += 1
            print(f"FAIL: {rel}\n  want {want}\n  got  {got}")
        else:
            if not quiet_ok:
                print(f"OK: {rel}")

    print(f"\nSummary: {total} checked | {bad} failed")
    return 0 if bad == 0 else 2


def make_canon_ledger(canon_dir: Path) -> None:
    """Rebuild CANON ledger excluding its own 30_LEDGER folder to avoid recursion."""
    canon_dir = canon_dir.resolve()
    ledger_dir = canon_dir / "30_LEDGER"
    ledger_dir.mkdir(parents=True, exist_ok=True)
    out = ledger_dir / "LEDGER__sha256.txt"

    files: list[Path] = []
    for p in canon_dir.rglob("*"):
        if p.is_file():
            # skip existing ledger folder contents
            if str(p).startswith(str(ledger_dir) + os.sep):
                continue
            files.append(p)

    files.sort(key=lambda x: str(x.relative_to(canon_dir)).replace(os.sep, "/"))

    with out.open("w", encoding="utf-8") as f:
        for p in files:
            rel = p.relative_to(canon_dir).as_posix()
            f.write(f"{sha256_file(p)}  {rel}\n")

    fp = sha256_file(out)
    (ledger_dir / "FINGERPRINT_SHA256_OF_LEDGER.txt").write_text(fp + "\n", encoding="utf-8")


def cmd_verify(args: argparse.Namespace) -> int:
    # WORK snapshot
    work_ledger = Path(args.work_ledger)
    work_root = Path(args.work_root)
    if not work_ledger.exists():
        print(f"ERROR: work ledger not found: {work_ledger}", file=sys.stderr)
        return 2
    if not work_root.exists():
        print(f"ERROR: work root not found: {work_root}", file=sys.stderr)
        return 2

    print("== VERIFY WORK ==")
    # ledger paths in your snapshots are often absolute; treat ledger root as '/' if absolute.
    # If ledger lines are absolute paths, we verify against filesystem root.
    # If they are relative, we verify against work_root.
    # Heuristic: if first path in ledger starts with '/', use root='/'.
    first_rel = None
    for _, rel, _ in iter_ledger_lines(work_ledger):
        first_rel = rel
        break
    if first_rel is None:
        print("ERROR: empty work ledger", file=sys.stderr)
        return 2

    if first_rel.startswith("/"):
        root = Path("/")
    else:
        root = work_root

    rc = verify_ledger(root, work_ledger, quiet_ok=args.quiet_ok)
    if rc != 0:
        return rc

    # Evidence ledger hash (optional)
    if args.evidence_ledger:
        ev = Path(args.evidence_ledger)
        if not ev.exists():
            print(f"ERROR: evidence ledger not found: {ev}", file=sys.stderr)
            return 2
        print("\n== EVIDENCE LEDGER SHA256 ==")
        print(sha256_file(ev), ev.name)

    # CANON ledger
    if args.canon_dir:
        canon_dir = Path(args.canon_dir)
        ledger = canon_dir / "30_LEDGER" / "LEDGER__sha256.txt"
        if not ledger.exists():
            print(f"ERROR: CANON ledger missing: {ledger}", file=sys.stderr)
            return 2
        print("\n== VERIFY CANON ==")
        rc = verify_ledger(canon_dir, ledger, quiet_ok=args.quiet_ok)
        if rc != 0:
            return rc
        fp = sha256_file(ledger)
        print(f"\nPACK_FINGERPRINT={fp}  (sha256 of CANON ledger)")
    return 0


def cmd_snapshot(args: argparse.Namespace) -> int:
    canon_dir = Path(args.canon_dir).resolve()
    out_dir = Path(args.out_dir).resolve()
    drops = [Path(p).resolve() for p in (args.drop or [])]

    if not canon_dir.exists():
        print(f"ERROR: canon dir not found: {canon_dir}", file=sys.stderr)
        return 2
    if out_dir.exists():
        print(f"ERROR: out_dir already exists: {out_dir}", file=sys.stderr)
        return 2

    print(f"Copy CANON -> {out_dir}")
    shutil.copytree(canon_dir, out_dir)

    (out_dir / "10_DROPS").mkdir(exist_ok=True)
    for d in drops:
        if d.exists():
            shutil.copy2(d, out_dir / "10_DROPS" / d.name)

    make_canon_ledger(out_dir)
    fp = (out_dir / "30_LEDGER" / "FINGERPRINT_SHA256_OF_LEDGER.txt").read_text(encoding="utf-8").strip()
    print(f"NEW_CANON_DIR={out_dir}")
    print(f"PACK_FINGERPRINT={fp}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    ap_v = sub.add_parser("verify", help="verify WORK ledger and CANON ledger")
    ap_v.add_argument("--work-ledger", required=True, help="path to LOCAL_STATE_LEDGER__WORK__*.txt")
    ap_v.add_argument("--work-root", required=True, help="path to WORK root (used if ledger has relative paths)")
    ap_v.add_argument("--canon-dir", help="path to CANON directory (optional)")
    ap_v.add_argument("--evidence-ledger", help="path to evidence ledger file (optional)")
    ap_v.add_argument("--quiet-ok", action="store_true", help="do not print OK lines (only summary)")

    ap_s = sub.add_parser("snapshot", help="create new immutable CANON snapshot and rebuild ledger")
    ap_s.add_argument("--canon-dir", required=True, help="existing CANON directory")
    ap_s.add_argument("--out-dir", required=True, help="new output directory (must not exist)")
    ap_s.add_argument("--drop", action="append", help="file(s) to copy into 10_DROPS", default=[])

    args = ap.parse_args()
    if args.cmd == "verify":
        return cmd_verify(args)
    if args.cmd == "snapshot":
        return cmd_snapshot(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
