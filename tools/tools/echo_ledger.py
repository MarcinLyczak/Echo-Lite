#!/usr/bin/env python3
"""Echo-Lite: make/verify SHA-256 ledger (sha256sum compatible).

Examples:
  # create ledger for current dir
  python3 tools/echo_ledger.py make . --out ledger/LEDGER__sha256.txt

  # verify ledger
  python3 tools/echo_ledger.py verify ledger/LEDGER__sha256.txt

Notes:
- Ledger format matches coreutils sha256sum: '<hash>  <path>'
- By default we skip the ledger file itself and hidden files/dirs.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Iterable, List, Tuple


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        while True:
            b = f.read(chunk_size)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def iter_files(root: Path, skip_hidden: bool = True) -> Iterable[Path]:
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root):
        dpath = Path(dirpath)
        if skip_hidden:
            dirnames[:] = [d for d in dirnames if not d.startswith('.')]
            filenames = [fn for fn in filenames if not fn.startswith('.')]
        for fn in filenames:
            p = dpath / fn
            if p.is_file():
                yield p


def write_ledger(root: Path, out_path: Path, exclude: List[Path]) -> int:
    root = root.resolve()
    out_path = out_path.resolve()
    exclude_set = {p.resolve() for p in exclude}

    entries: List[Tuple[str, str]] = []
    for p in iter_files(root):
        rp = p.resolve()
        if rp in exclude_set:
            continue
        # also skip output ledger path even if not explicitly excluded
        if rp == out_path:
            continue
        rel = rp.relative_to(root).as_posix()
        entries.append((sha256_file(rp), rel))

    entries.sort(key=lambda x: x[1])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open('w', encoding='utf-8', newline='\n') as f:
        for h, rel in entries:
            f.write(f"{h}  {rel}\n")

    print(f"Wrote ledger: {out_path} ({len(entries)} files)")
    return 0


def verify_ledger(root: Path, ledger_path: Path) -> int:
    root = root.resolve()
    ledger_path = ledger_path.resolve()

    if not ledger_path.exists():
        print(f"ERROR: ledger not found: {ledger_path}")
        return 2

    bad = 0
    total = 0

    for line_no, line in enumerate(ledger_path.read_text(encoding='utf-8').splitlines(), start=1):
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) < 2:
            print(f"WARN line {line_no}: malformed: {line}")
            continue
        want = parts[0]
        rel = parts[1]
        p = root / rel
        total += 1
        if not p.exists():
            bad += 1
            print(f"MISSING: {rel}")
            continue
        got = sha256_file(p)
        if got.lower() != want.lower():
            bad += 1
            print(f"FAIL: {rel}\n  want {want}\n  got  {got}")
        else:
            print(f"OK: {rel}")

    print(f"\nSummary: {total} checked | {bad} failed")
    return 0 if bad == 0 else 2


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)

    ap_make = sub.add_parser('make', help='create ledger')
    ap_make.add_argument('root', help='root directory')
    ap_make.add_argument('--out', required=True, help='output ledger path')
    ap_make.add_argument('--exclude', action='append', default=[], help='relative paths to exclude (repeatable)')

    ap_ver = sub.add_parser('verify', help='verify ledger')
    ap_ver.add_argument('ledger', help='ledger file path')
    ap_ver.add_argument('--root', default='.', help='root directory used when ledger was made (default: .)')

    args = ap.parse_args()

    if args.cmd == 'make':
        root = Path(args.root)
        out = Path(args.out)
        exclude = [root / Path(x) for x in args.exclude]
        return write_ledger(root, out, exclude=exclude)

    if args.cmd == 'verify':
        root = Path(args.root)
        ledger = Path(args.ledger)
        return verify_ledger(root, ledger)

    return 2


if __name__ == '__main__':
    raise SystemExit(main())
