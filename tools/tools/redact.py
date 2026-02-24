#!/usr/bin/env python3
"""Simple redaction helper for logs/text.

This is intentionally conservative and minimal. It masks:
- email addresses
- phone-like digit runs (7-15 digits, allowing spaces/dashes)

Optionally, you can pass a `--rules` file with extra regex replacements, one per line:
- `REGEX`                          -> replaced with [REDACTED_CUSTOM]
- `REGEX => REPLACEMENT`           -> replaced with the given replacement

Lines starting with `#` are ignored.

Usage:
  python3 tools/tools/redact.py in.txt > out.txt
  cat in.txt | python3 tools/tools/redact.py - > out.txt
  python3 tools/tools/redact.py in.txt --rules rules.txt > out.txt
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
# very loose: sequences that look like phone numbers (avoid dates by requiring >=7 digits total)
PHONE_RE = re.compile(r"(?:(?:\+|00)?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)?\d(?:[\s-]?\d){6,14}")


def load_rules(path: Path) -> List[Tuple[re.Pattern, str]]:
    rules: List[Tuple[re.Pattern, str]] = []
    if not path.exists():
        raise FileNotFoundError(str(path))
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


def redact(text: str, extra_rules: List[Tuple[re.Pattern, str]] | None = None) -> str:
    text = EMAIL_RE.sub("[REDACTED_EMAIL]", text)

    # replace phones but keep short numeric tokens intact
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path", help="input file path or '-' for stdin")
    ap.add_argument("--rules", help="optional regex rules file", default=None)
    args = ap.parse_args()

    rules = None
    if args.rules:
        rules = load_rules(Path(args.rules))

    if args.path == "-":
        data = sys.stdin.read()
    else:
        data = Path(args.path).read_text(encoding="utf-8", errors="replace")

    sys.stdout.write(redact(data, rules))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
