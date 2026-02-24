#!/usr/bin/env python3
"""Echo-Lite: compute a *suggested* F2 series from an H_t log.

Context:
- Echo-Lite v0.1 treats F2 primarily as a manual control signal.
- This tool provides an optional heuristic that can fill missing F2 values
  (without overwriting existing ones, unless you ask).

Heuristic (windowed):
- r_t: fraction of steps with a valid hash_y (or verified hash_y if --verify-hash-y)
- k_t: fraction of steps flagged as contradiction (optional fields)
- q_t: fraction of L_t switches in the window

F2_t = clamp( w1*r_t + w2*(1-k_t) + w3*(1-q_t) )

By default, it writes nothing. Use --apply to emit a new JSONL.

Usage (repo root):
  python3 tools/tools/echo_compute_f2.py tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --window 10 --apply
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List

__version__ = "0.1.0"
HEX64 = set("0123456789abcdef")


def clamp01(x: float) -> float:
    return 0.0 if x < 0.0 else 1.0 if x > 1.0 else x


def is_hex64(s: Any) -> bool:
    if not isinstance(s, str) or len(s) != 64:
        return False
    ss = s.lower()
    return all(c in HEX64 for c in ss)


def sha256_hex(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def iter_json_objects(text: str) -> Iterable[Dict[str, Any]]:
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
    txt = path.read_text(encoding="utf-8")
    return list(iter_json_objects(txt))


@dataclass
class Step:
    t: int
    L: int
    row: Dict[str, Any]


def extract_steps(rows: List[Dict[str, Any]]) -> List[Step]:
    steps: List[Step] = []
    for row in rows:
        t = row.get("t")
        L = row.get("L_t")
        if isinstance(t, int) and isinstance(L, int):
            steps.append(Step(t=t, L=L, row=row))
    steps.sort(key=lambda s: s.t)
    return steps


def is_contradiction(row: Dict[str, Any], treat_missing_as_contradiction: bool) -> bool:
    if row.get("contradiction") is True:
        return True
    cs = row.get("contradictions")
    if isinstance(cs, list) and len(cs) > 0:
        return True
    if treat_missing_as_contradiction:
        claims = row.get("claims")
        if isinstance(claims, list):
            for c in claims:
                if isinstance(c, dict) and c.get("kind") == "BRAKI":
                    return True
    return False


def has_hash_y(row: Dict[str, Any], verify: bool) -> bool:
    hy = row.get("hash_y")
    if not is_hex64(hy):
        return False
    if not verify:
        return True
    y = row.get("y_t")
    if not isinstance(y, str):
        return False
    return sha256_hex(y.encode("utf-8")) == hy.lower()


def compute_switch_ratio(levels: List[int]) -> float:
    if len(levels) <= 1:
        return 0.0
    switches = sum(1 for i in range(1, len(levels)) if levels[i] != levels[i - 1])
    return switches / float(len(levels) - 1)


def quantize_f2(x: float) -> float:
    return max(0.0, min(1.0, round(x * 3.0) / 3.0))


def write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for obj in rows:
            f.write(json.dumps(obj, ensure_ascii=False))
            f.write("\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", help="H_t log (JSONL or concatenated JSON objects)")
    ap.add_argument("--window", type=int, default=10, help="window size for r/k/q (default: 10)")
    ap.add_argument("--w1", type=float, default=0.5, help="weight for r_t")
    ap.add_argument("--w2", type=float, default=0.3, help="weight for (1-k_t)")
    ap.add_argument("--w3", type=float, default=0.2, help="weight for (1-q_t)")
    ap.add_argument("--verify-hash-y", action="store_true", help="treat hash_y as sha256(y_t) and verify")
    ap.add_argument("--treat-missing-as-contradiction", action="store_true", help="count BRAKI claims as contradiction events")
    ap.add_argument("--quantize", action="store_true", help="quantize to {0, 0.33, 0.66, 1.00}")
    ap.add_argument("--field", default="F2", help="field name to write when applying (default: F2)")
    ap.add_argument("--overwrite", action="store_true", help="overwrite existing field values")
    ap.add_argument("--apply", action="store_true", help="write a new log with computed values")
    ap.add_argument("--out", type=str, default=None, help="output path for --apply")
    ap.add_argument("--json", action="store_true", help="output JSON summary")
    ap.add_argument("--version", action="store_true", help="print version and exit")
    args = ap.parse_args()

    if args.version:
        print(__version__)
        return 0

    try:
        rows = load_rows(Path(args.log))
    except Exception as e:
        print(f"ERROR: cannot read/parse log: {e}")
        return 3

    steps = extract_steps(rows)
    if not steps:
        print("No steps parsed (need at least t and L_t).")
        return 2

    w = max(1, int(args.window))
    r_flag = [1.0 if has_hash_y(s.row, verify=args.verify_hash_y) else 0.0 for s in steps]
    k_flag = [1.0 if is_contradiction(s.row, treat_missing_as_contradiction=args.treat_missing_as_contradiction) else 0.0 for s in steps]
    Ls = [s.L for s in steps]

    f2_series: List[float] = []
    metrics: List[Dict[str, float]] = []

    for i in range(len(steps)):
        a = max(0, i - w + 1)
        b = i + 1
        r = sum(r_flag[a:b]) / float(b - a)
        k = sum(k_flag[a:b]) / float(b - a)
        q = compute_switch_ratio(Ls[a:b])
        f2 = clamp01(args.w1 * r + args.w2 * (1.0 - k) + args.w3 * (1.0 - q))
        if args.quantize:
            f2 = quantize_f2(f2)
        f2_series.append(f2)
        metrics.append({"r_t": r, "k_t": k, "q_t": q})

    if args.apply:
        field = str(args.field)
        for i, s in enumerate(steps):
            if (not args.overwrite) and (field in s.row) and (s.row.get(field) is not None):
                continue
            s.row[field] = f2_series[i]

        out_path = Path(args.out) if args.out else Path(args.log).with_suffix("")
        if args.out is None:
            out_path = Path(str(out_path) + "_f2.jsonl")
        write_jsonl(out_path, rows)

    summary = {
        "entries": len(steps),
        "window": w,
        "weights": {"w1": args.w1, "w2": args.w2, "w3": args.w3},
        "verify_hash_y": bool(args.verify_hash_y),
        "field": args.field,
        "applied": bool(args.apply),
        "out": str(out_path) if args.apply else None,
        "F2": {"min": min(f2_series), "max": max(f2_series), "mean": sum(f2_series) / float(len(f2_series)), "last": f2_series[-1]},
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    print(f"Entries: {summary['entries']} | window={w} | F2_last={summary['F2']['last']:.2f}")
    tail = list(range(max(0, len(steps) - 10), len(steps)))
    for i in tail:
        t = steps[i].t
        m = metrics[i]
        print(f"t={t:>4}  F2={f2_series[i]:.2f}  r={m['r_t']:.2f}  k={m['k_t']:.2f}  q={m['q_t']:.2f}")

    if args.apply:
        print(f"Wrote: {out_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
