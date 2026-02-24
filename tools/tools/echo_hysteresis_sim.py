#!/usr/bin/env python3
"""Echo-Lite: hysteresis + smoothing simulator (no deps).

Usage (repo root):
  python3 tools/tools/echo_hysteresis_sim.py --signal convergent --steps 60 --plot
"""

from __future__ import annotations

import argparse
import json
import math
import random
from typing import List, Tuple

__version__ = "0.1.0"


def clamp01(x: float) -> float:
    return 0.0 if x < 0.0 else 1.0 if x > 1.0 else x


def rolling_mean(values: List[float], k: int) -> List[float]:
    if k <= 1:
        return list(values)
    out: List[float] = []
    for i in range(len(values)):
        w = values[max(0, i - k + 1) : i + 1]
        out.append(sum(w) / len(w))
    return out


def hysteresis_levels(
    f2: List[float],
    L0: int,
    lmax: int,
    th_up: float,
    th_down: float,
    smooth_k: int,
) -> Tuple[List[int], List[float]]:
    s = rolling_mean(f2, smooth_k)
    L: List[int] = []
    current = int(L0)
    for i in range(len(f2)):
        if s[i] > th_up:
            current = min(current + 1, lmax)
        elif s[i] < th_down:
            current = max(current - 1, 0)
        L.append(current)
    return L, s


def gen_signal(name: str, steps: int, seed: int, noise: float, period: int) -> List[float]:
    rnd = random.Random(seed)
    out: List[float] = []

    if name == "convergent":
        x = 0.15
        for _ in range(steps):
            x = x + 0.08 * (1.0 - x)
            x = clamp01(x + rnd.uniform(-noise, noise))
            out.append(x)
        return out

    if name == "oscillatory":
        for t in range(steps):
            x = 0.5 + 0.35 * math.sin(2.0 * math.pi * t / max(2, period))
            x = clamp01(x + rnd.uniform(-noise, noise))
            out.append(x)
        return out

    if name == "noisy":
        x = 0.5
        for _ in range(steps):
            x = clamp01(x + rnd.uniform(-0.12, 0.12) + rnd.uniform(-noise, noise))
            out.append(x)
        return out

    raise ValueError(f"unknown signal: {name}")


def ascii_bar(x: float, width: int = 40) -> str:
    n = int(round(clamp01(x) * width))
    return "█" * n + "·" * (width - n)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--signal", choices=["convergent", "oscillatory", "noisy"], default="convergent")
    ap.add_argument("--steps", type=int, default=60)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--noise", type=float, default=0.02)
    ap.add_argument("--period", type=int, default=20)
    ap.add_argument("--l0", type=int, default=2)
    ap.add_argument("--lmax", type=int, default=5)
    ap.add_argument("--th-up", type=float, default=0.66)
    ap.add_argument("--th-down", type=float, default=0.33)
    ap.add_argument("--smooth", type=int, default=3)
    ap.add_argument("--plot", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--version", action="store_true")
    args = ap.parse_args()

    if args.version:
        print(__version__)
        return 0

    steps = int(args.steps)
    f2 = gen_signal(args.signal, steps=steps, seed=int(args.seed), noise=float(args.noise), period=int(args.period))
    L, s = hysteresis_levels(
        f2,
        L0=int(args.l0),
        lmax=int(args.lmax),
        th_up=float(args.th_up),
        th_down=float(args.th_down),
        smooth_k=int(args.smooth),
    )

    if args.json:
        print(
            json.dumps(
                {
                    "signal": args.signal,
                    "series": [
                        {"t": t, "F2": round(f2[t], 6), "smooth": round(s[t], 6), "L": int(L[t])}
                        for t in range(steps)
                    ],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    print("t,F2,smooth,L")
    for t in range(steps):
        print(f"{t},{f2[t]:.4f},{s[t]:.4f},{L[t]}")

    if args.plot:
        print("\nASCII plot (F2 + smooth + L):")
        for t in range(steps):
            print(f"t={t:>3} L={L[t]}  F2 {ascii_bar(f2[t])}  smooth {ascii_bar(s[t])}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
