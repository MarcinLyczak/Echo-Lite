#!/usr/bin/env python3
"""Echo-Lite: generate a short operational report from an H_t JSON/JSONL log.

What it does:
- Computes mode distribution
- Detects raw L_t switching ("thrash")
- Computes smoothed F2 and suggests next L using a hysteresis controller
- Optional: apply the suggested L_t back into the log (writes a new file)

Design goals:
- zero external deps
- resilient to "JSONL" vs "concatenated JSON" formatting

Usage (repo root):
  python3 tools/tools/echo_ht_report.py tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5

Exit codes:
- 0: OK
- 2: no steps parsed
- 3: file/parse error
"""

from __future__ import annotations

import argparse
import json
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

__version__ = "0.1.5"

TH_UP_DEFAULT = 0.66
TH_DOWN_DEFAULT = 0.33


@dataclass
class Step:
    t: int
    mode: str
    L: int
    F2: Optional[float]


def rolling_mean(values: List[float], k: int) -> List[float]:
    if k <= 1:
        return list(values)
    out: List[float] = []
    for i in range(len(values)):
        window = values[max(0, i - k + 1) : i + 1]
        out.append(sum(window) / len(window))
    return out


def hysteresis_levels(
    f2: List[float],
    L0: int,
    lmax: int,
    th_up: float,
    th_down: float,
    smooth_k: int = 3,
) -> Tuple[List[int], List[float]]:
    """Return (suggested_levels, smoothed_signal)."""
    s = rolling_mean(f2, smooth_k)
    L: List[int] = []
    current = L0
    for i in range(len(f2)):
        if s[i] > th_up:
            current = min(current + 1, lmax)
        elif s[i] < th_down:
            current = max(current - 1, 0)
        L.append(current)
    return L, s


def thrash_segments(
    levels: List[int],
    window: int = 10,
    switches_threshold: int = 4,
) -> List[Tuple[int, int, int]]:
    """Return segments (start_idx, end_idx, num_switches) where switching is high."""
    if len(levels) < 2:
        return []

    sw = [1 if levels[i] != levels[i - 1] else 0 for i in range(1, len(levels))]
    segments: List[Tuple[int, int, int]] = []

    for start in range(0, len(sw)):
        end = min(len(sw), start + window)
        cnt = sum(sw[start:end])
        if cnt >= switches_threshold:
            segments.append((start, end, cnt))

    if not segments:
        return []

    # coalesce overlaps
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
    txt = path.read_text(encoding="utf-8")
    return list(iter_json_objects(txt))


def extract_steps(rows: List[Dict[str, Any]]) -> List[Step]:
    steps: List[Step] = []
    for obj in rows:
        t = obj.get("t")
        mode = obj.get("mode")
        L = obj.get("L_t")
        f2 = obj.get("F2")
        if isinstance(t, int) and isinstance(mode, str) and isinstance(L, int):
            steps.append(
                Step(
                    t=t,
                    mode=mode,
                    L=L,
                    F2=float(f2) if isinstance(f2, (int, float)) else None,
                )
            )
    steps.sort(key=lambda s: s.t)
    return steps


def write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for obj in rows:
            f.write(json.dumps(obj, ensure_ascii=False))
            f.write("\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("log", help="H_t log (JSONL or concatenated JSON objects)")
    ap.add_argument("--lmax", type=int, default=5, help="Echo-Lite L_max policy")
    ap.add_argument("--th-up", type=float, default=TH_UP_DEFAULT)
    ap.add_argument("--th-down", type=float, default=TH_DOWN_DEFAULT)
    ap.add_argument("--smooth", type=int, default=3, help="rolling mean window for F2")
    ap.add_argument("--json", action="store_true", help="output JSON report")
    ap.add_argument("--apply", action="store_true", help="write a corrected log with suggested L_t")
    ap.add_argument("--out", type=str, default=None, help="output path for --apply")
    ap.add_argument("--keep-raw", action="store_true", help="preserve previous L_t in L_t_raw when applying")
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
        print("No steps parsed.")
        return 2

    modes: Dict[str, int] = {}
    for s in steps:
        modes[s.mode] = modes.get(s.mode, 0) + 1

    levels_raw = [s.L for s in steps]
    switches_raw = sum(1 for i in range(1, len(levels_raw)) if levels_raw[i] != levels_raw[i - 1])

    f2_vals = [s.F2 for s in steps if s.F2 is not None]
    f2_missing = sum(1 for s in steps if s.F2 is None)

    # Build F2 series for controller: forward-fill missing with last known.
    f2_for_calc: List[float] = []
    last = float(f2_vals[0]) if f2_vals else 0.66
    for s in steps:
        if s.F2 is None:
            f2_for_calc.append(last)
        else:
            last = float(s.F2)
            f2_for_calc.append(last)

    suggested_levels, _smoothed = hysteresis_levels(
        f2_for_calc,
        L0=levels_raw[0],
        lmax=args.lmax,
        th_up=args.th_up,
        th_down=args.th_down,
        smooth_k=args.smooth,
    )

    thrash = thrash_segments(suggested_levels, window=10, switches_threshold=4)

    report: Dict[str, Any] = {
        "entries": len(steps),
        "modes": dict(sorted(modes.items(), key=lambda kv: (-kv[1], kv[0]))),
        "levels": {
            "min": min(levels_raw),
            "max": max(levels_raw),
            "switches": switches_raw,
            "first": levels_raw[0],
            "last": levels_raw[-1],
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

    if args.apply:
        sug_by_t = {s.t: suggested_levels[i] for i, s in enumerate(steps)}
        for obj in rows:
            t = obj.get("t")
            if isinstance(t, int) and t in sug_by_t:
                if args.keep_raw and "L_t_raw" not in obj:
                    obj["L_t_raw"] = obj.get("L_t")
                obj["L_t"] = int(sug_by_t[t])

        out_path = Path(args.out) if args.out else Path(args.log).with_suffix("")
        if args.out is None:
            out_path = Path(str(out_path) + "_corrected.jsonl")

        write_jsonl(out_path, rows)
        report["apply"] = {"written": True, "out": str(out_path), "keep_raw": bool(args.keep_raw)}

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"Entries: {report['entries']}")
    print("Modes:")
    for k, v in report["modes"].items():
        print(f" - {k}: {v}")

    lv = report["levels"]
    print(
        f"Levels (raw): min={lv['min']} max={lv['max']} switches={lv['switches']} first={lv['first']} last={lv['last']}"
    )
    f2 = report["F2"]
    print(f"F2: missing={f2['missing']} min={f2['min']} max={f2['max']} mean={f2['mean']}")

    h = report["hysteresis"]
    print(
        f"Suggested L (hysteresis): last={h['suggested_last']} (L_max={h['lmax']} θ_up={h['th_up']} θ_down={h['th_down']} smooth={h['smooth']})"
    )

    if report["thrash_segments"]:
        print("THRASH WARNING: frequent level switching detected in these ranges:")
        for seg in report["thrash_segments"]:
            print(
                f" - steps {seg['start_step']}..{seg['end_step']} (>= {seg['switches_in_window']} switches/10)"
            )
        print("Action: reset to L1 and restate goal in 1–3 sentences.")

    if args.apply:
        print(f"Wrote corrected log: {report['apply']['out']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
