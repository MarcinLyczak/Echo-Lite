#!/usr/bin/env python3
"""echo_stack.py — build a public-safe “stack pack” from a private source.

A stack pack is a small folder containing:
- redacted excerpt (shareable)
- claims template
- action template
- SHA-256 sums

Optionally it may also include a copy of the raw input (PRIVATE — do not commit).

Usage:
  python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo --no-raw
  python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo --rules rules.txt
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
from pathlib import Path
from typing import List, Tuple
import re

# keep redaction logic self-contained (no import gymnastics)
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"(?:(?:\+|00)?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)?\d(?:[\s-]?\d){6,14}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_rules(path: Path) -> List[Tuple[re.Pattern, str]]:
    rules: List[Tuple[re.Pattern, str]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if "=>" in s:
            pat, repl = s.split("=>", 1)
            pat = pat.strip()
            repl = repl.strip()
        else:
            pat, repl = s, "[REDACTED_CUSTOM]"
        rules.append((re.compile(pat), repl))
    return rules


def redact_text(text: str, extra_rules: List[Tuple[re.Pattern, str]] | None) -> str:
    text = EMAIL_RE.sub("[REDACTED_EMAIL]", text)

    def _phone_sub(m: re.Match) -> str:
        s = m.group(0)
        digits = re.sub(r"\D", "", s)
        if len(digits) < 7:
            return s
        return "[REDACTED_PHONE]"

    text = PHONE_RE.sub(_phone_sub, text)

    if extra_rules:
        for pat, repl in extra_rules:
            text = pat.sub(repl, text)
    return text


CLAIMS_TEMPLATE = """# Claims (template)

Source: <describe the private source briefly>
Risk level (L0–L5): <fill>

List claims derived from the excerpt, tagging each:

- [SUPPORTED] <claim>  (pointer: <file/hash>)
- [PLAUSIBLE] <claim>
- [UNKNOWN] <claim> (needs data)

Notes:
- Keep this factual. Avoid speculation.
"""

ACTIONS_TEMPLATE = """# Actions / decisions (template)

What this excerpt *shows*:
- ...

What it does *not* show:
- ...

Next steps:
1) ...
2) ...

Constraints / assumptions:
- ...

Publish checklist:
- [ ] excerpt anonymized
- [ ] no personal identifiers remain
- [ ] hashes recorded
"""


def cmd_make(inp: Path, out_root: Path, name: str, no_raw: bool, rules_path: Path | None) -> None:
    if not inp.exists():
        raise FileNotFoundError(str(inp))

    pack = out_root / name
    pack.mkdir(parents=True, exist_ok=True)

    ext = inp.suffix or ".txt"
    raw_dst = pack / f"00_raw{ext}"
    red_dst = pack / f"10_redacted{ext}"

    rules = load_rules(rules_path) if rules_path else None

    # copy raw (optional)
    if not no_raw:
        shutil.copyfile(inp, raw_dst)

    # produce redacted
    data = inp.read_text(encoding="utf-8", errors="replace")
    red_dst.write_text(redact_text(data, rules), encoding="utf-8")

    (pack / "20_claims.md").write_text(CLAIMS_TEMPLATE, encoding="utf-8")
    (pack / "30_actions.md").write_text(ACTIONS_TEMPLATE, encoding="utf-8")

    # sha256 sums
    lines = []
    for p in sorted(pack.iterdir()):
        if p.is_file():
            lines.append(f"{sha256_file(p)}  {p.name}")
    (pack / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("make", help="create a stack pack")
    m.add_argument("--in", dest="inp", required=True, help="input transcript/text file")
    m.add_argument("--out", dest="out", required=True, help="output folder (will create <out>/<name>/)")
    m.add_argument("--name", required=True, help="stack pack name")
    m.add_argument("--no-raw", action="store_true", help="do not include a copy of the raw input in the pack")
    m.add_argument("--rules", default=None, help="optional redaction rules file")

    args = ap.parse_args()

    if args.cmd == "make":
        cmd_make(Path(args.inp), Path(args.out), args.name, args.no_raw, Path(args.rules) if args.rules else None)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
