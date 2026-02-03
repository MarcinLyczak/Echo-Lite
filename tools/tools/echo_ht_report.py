#!/usr/bin/env python3
"""Echo-Lite: generate a short operational report from H_t JSONL.

- Computes mode distribution
- Detects L_t thrash (level-switching)
- Computes smoothed F2 and suggests next L using hysteresis

Usage:
  python3 tools/echo_ht_report.py examples/ECHO_Ht__seed__2026-01-29.jsonl
"""

from __future__ import annotations

import argparse
import json
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

TH_UP_DEFAULT = 0.66
TH_DOWN_DEFAULT = 0.33


@dataclass
class Step:
    t: int
    mode: str
    L: int
    F2: Optional[float]


def load_steps(path: Path) -> List[Step]:
    steps: List[Step] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        obj = json.loads(line)
        if not isinstance(obj, dict):
            continue
        t = obj.get("t")
        mode = obj.get("mode")
        L = obj.get("L_t")
        f2 = obj.get("F2")
        if isinstance(t, int) and isinstance(mode, str) and isinstance(L, int):
            steps.append(Step(t=t, mode=mode, L=L, F2=f2 if isinstance(f2, (int, float)) else None))
    steps.sort(key=lambda s: s.t)
    return steps


def rolling_mean(values: List[float], k: int) -> List[float]:
    out: List[float] = []
    for i in range(len(values)):
        window = values[max(0, i - k + 1): i + 1]
        out.append(sum(window) / len(window))
    return out


def hysteresis_levels(
    f2: List[float],
    L0: int,
    lmax: int,
    th_up: float,
    th_down: float,
    smooth_k: int = 3,
) -> List[int]:
    s = rolling_mean(f2, smooth_k)
    L: List[int] = [L0]
    for i in range(len(f2)):
        current = L[-1]
        if s[i] > th_up:
            nxt = min(current + 1, lmax)
        elif s[i] < th_down:
            nxt = max(current - 1, 0)
        else:
            nxt = current
        L.append(nxt)
    return L[1:]


def thrash_segments(levels: List[int], window: int = 10, switches_threshold: int = 4) -> List[Tuple[int, int, int]]:
    """Return segments (start_idx, end_idx, num_switches) where switching is high."""
    if len(levels) < 2:
        return []

    # switch count per step
    sw = [1 if levels[i] != levels[i-1] else 0 for i in range(1, len(levels))]

    segments: List[Tuple[int, int, int]] = []
    for start in range(0, len(sw)):
        end = min(len(sw), start + window)
        cnt = sum(sw[start:end])
        if cnt >= switches_threshold:
            # store in step indices (0-based steps)
            segments.append((start, end, cnt))
    # coalesce overlapping
    if not segments:
        return []

    merged: List[Tuple[int, int, int]] = []
    cs, ce, cc = segments[0]
    for s, e, c in segments[1:]:
        if s <= ce:
            ce = max(ce, e)
            cc = max(cc, c)
        else:
            merged.append((cs, ce, cc))
            cs, ce, cc = s, e, c
    merged.append((cs, ce, cc))
    return merged


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", help="H_t JSONL")
    ap.add_argument("--lmax", type=int, default=5, help="Echo-Lite L_max policy")
    ap.add_argument("--th-up", type=float, default=TH_UP_DEFAULT)
    ap.add_argument("--th-down", type=float, default=TH_DOWN_DEFAULT)
    ap.add_argument("--smooth", type=int, default=3, help="rolling mean window for F2")
    ap.add_argument("--json", action="store_true", help="output JSON report")
    args = ap.parse_args()

    steps = load_steps(Path(args.log))
    if not steps:
        print("No steps parsed.")
        return 2

    modes: Dict[str, int] = {}
    for s in steps:
        modes[s.mode] = modes.get(s.mode, 0) + 1

    levels = [s.L for s in steps]
    switches = sum(1 for i in range(1, len(levels)) if levels[i] != levels[i-1])

    f2_vals = [s.F2 for s in steps if s.F2 is not None]
    f2_missing = sum(1 for s in steps if s.F2 is None)

    # only compute suggestion if we have F2 for all steps; otherwise do partial with last known
    f2_for_calc: List[float] = []
    last = 0.66
    for s in steps:
        if s.F2 is None:
            f2_for_calc.append(last)
        else:
            last = float(s.F2)
            f2_for_calc.append(last)

    suggested_levels = hysteresis_levels(
        f2_for_calc,
        L0=levels[0],
        lmax=args.lmax,
        th_up=args.th_up,
        th_down=args.th_down,
        smooth_k=args.smooth,
    )

    thrash = thrash_segments(suggested_levels, window=10, switches_threshold=4)

    report = {
        "entries": len(steps),
        "modes": dict(sorted(modes.items(), key=lambda kv: (-kv[1], kv[0]))),
        "levels": {
            "min": min(levels),
            "max": max(levels),
            "switches": switches,
            "first": levels[0],
            "last": levels[-1],
        },
        "F2": {
            "missing": f2_missing,
            "min": min(f2_vals) if f2_vals else None,
            "max": max(f2_vals) if f2_vals else None,
            "mean": statistics.mean(f2_vals) if f2_vals else None,
        },
        "hysteresis": {
            "th_up": args.th_up,
            "th_down": args.th_down,
            "smooth": args.smooth,
            "lmax": args.lmax,
            "suggested_last": suggested_levels[-1],
        },
        "thrash_segments": [
            {"start_step": s, "end_step": e, "switches_in_window": c} for s, e, c in thrash
        ],
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"Entries: {report['entries']}")
    print("Modes:")
    for k, v in report["modes"].items():
        print(f"  - {k}: {v}")

    lv = report["levels"]
    print(f"Levels (raw): min={lv['min']} max={lv['max']} switches={lv['switches']} first={lv['first']} last={lv['last']}")

    f2 = report["F2"]
    print(f"F2: missing={f2['missing']} min={f2['min']} max={f2['max']} mean={f2['mean']}")

    h = report["hysteresis"]
    print(f"Suggested L (hysteresis): last={h['suggested_last']} (L_max={h['lmax']} θ_up={h['th_up']} θ_down={h['th_down']} smooth={h['smooth']})")

    if report["thrash_segments"]:
        print("THRASH WARNING: frequent level switching detected in these ranges:")
        for seg in report["thrash_segments"]:
            print(f"  - steps {seg['start_step']}..{seg['end_step']} (>= {seg['switches_in_window']} switches/10)")
        print("Action: reset to L1 and restate goal in 1–3 sentences.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
