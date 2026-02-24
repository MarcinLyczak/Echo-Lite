#!/usr/bin/env python3
"""Echo-Lite: inspect / explain L_t levels.

Two common uses:
1) Print a short reference table for the proposed 0–7 "audit progress" ladder.
2) Analyze a given H_t log and summarize its L_t distribution / switching.

Design goals:
- zero external deps
- resilient to JSONL vs concatenated JSON objects
- privacy-first defaults (does not print w_t/y_t unless explicitly requested)

Usage:
  # reference
  python3 tools/tools/echo_levels.py --ref

  # analyze a log
  python3 tools/tools/echo_levels.py Ht.jsonl --lmax 5

Exit codes:
- 0: OK
- 2: no steps parsed
- 3: file/parse error
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

__version__ = "0.1.0"


REF_TABLE = [
    (0, "Unstructured notes / minimal logging."),
    (1, "Structured H_t JSONL with required fields."),
    (2, "Replayable context pointers; run validation occasionally."),
    (3, "Tamper-evident hash chain (EchoHash v1 fields)."),
    (4, "Signed snapshots / ledgers."),
    (5, "Independent verification possible (retention + published hashes)."),
    (6, "Transparency / witness (e.g., Rekor / CT-style)."),
    (7, "Supply-chain aligned maturity (provenance / SLSA-like)."),
]


@dataclass
class Step:
    t: int
    L: int
    mode: Optional[str]


def iter_json_objects(text: str) -> Iterable[Dict[str, Any]]:
    """Parse a stream of JSON objects (JSONL or concatenated JSON)."""
    dec = json.JSONDecoder()
    i = 0
    n = len(text)
    while i < n:
        while i < n and text[i].isspace():
            i += 1
        if i >= n:
            break
        obj, j = dec.raw_decode(text, i)
        if isinstance(obj, dict):
            yield obj
        i = j


def load_rows(path: Path) -> List[Dict[str, Any]]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    return list(iter_json_objects(txt))


def extract_steps(rows: List[Dict[str, Any]]) -> List[Step]:
    steps: List[Step] = []
    for obj in rows:
        t = obj.get("t")
        L = obj.get("L_t")
        mode = obj.get("mode")
        if isinstance(t, int) and isinstance(L, int):
            steps.append(Step(t=t, L=L, mode=mode if isinstance(mode, str) else None))
    steps.sort(key=lambda s: s.t)
    return steps


def summarize(steps: List[Step], lmax: int) -> Dict[str, Any]:
    if not steps:
        return {"count": 0}

    levels = [s.L for s in steps]
    switches = sum(1 for i in range(1, len(levels)) if levels[i] != levels[i - 1])
    out_of_policy = sorted({L for L in levels if L > lmax})

    # counts
    counts: Dict[int, int] = {}
    for L in levels:
        counts[L] = counts.get(L, 0) + 1

    return {
        "count": len(levels),
        "t_min": steps[0].t,
        "t_max": steps[-1].t,
        "L_min": min(levels),
        "L_max": max(levels),
        "switches": switches,
        "counts": {str(k): counts[k] for k in sorted(counts)},
        "out_of_policy": out_of_policy,
        "lmax_policy": lmax,
    }


def print_ref() -> None:
    print("Proposed audit progress ladder (L_t):")
    for L, desc in REF_TABLE:
        print(f"  L{L}: {desc}")
    print()
    print("Full text reference:")
    print("  tools/docs/AUDIT_LEVELS.md")
    print("  tools/docs/AUDIT_LEVELS.pl.md")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", nargs="?", type=str, help="H_t log as JSONL / concatenated JSON")
    ap.add_argument("--lmax", type=int, default=5, help="Echo-Lite L_max policy (default: 5)")
    ap.add_argument("--ref", action="store_true", help="Print a short level reference table")
    ap.add_argument("--json", action="store_true", help="Output summary as JSON")
    args = ap.parse_args()

    if args.ref and not args.log:
        print_ref()
        return 0

    if not args.log:
        ap.print_help()
        return 0

    try:
        rows = load_rows(Path(args.log))
    except Exception as e:
        print(f"ERROR: failed to read/parse: {e}")
        return 3

    steps = extract_steps(rows)
    if not steps:
        print("ERROR: no valid steps parsed (need at least {t:int, L_t:int}).")
        return 2

    s = summarize(steps, lmax=args.lmax)

    if args.json:
        print(json.dumps(s, ensure_ascii=False, indent=2))
    else:
        print(f"steps: {s['count']}  t: {s['t_min']}..{s['t_max']}")
        print(f"L_t:  min={s['L_min']}  max={s['L_max']}  switches={s['switches']}")
        print(f"policy: lmax={s['lmax_policy']}")
        if s["out_of_policy"]:
            print(f"WARN: levels above policy lmax: {s['out_of_policy']}")
        print("counts:")
        for k, v in s["counts"].items():
            print(f"  L{k}: {v}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
