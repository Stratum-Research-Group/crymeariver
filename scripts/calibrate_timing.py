#!/usr/bin/env python3
"""Synthetic-leak calibration curve for Welch's t-test timing harness (section E)."""

from __future__ import annotations

import math
import random

SEED = 20261224
REPEATS = 40
N_PER_ARM = 500
ALPHA_T = 4.5  # standard TVLA/dudect threshold


def welch_t(xs: list[float], ys: list[float]) -> float:
    nx, ny = len(xs), len(ys)
    mx = sum(xs) / nx
    my = sum(ys) / ny
    vx = sum((x - mx) ** 2 for x in xs) / (nx - 1)
    vy = sum((y - my) ** 2 for y in ys) / (ny - 1)
    denom = math.sqrt(vx / nx + vy / ny)
    return 0.0 if denom == 0.0 else (mx - my) / denom


def main() -> int:
    rng = random.Random(SEED)
    print(f"Calibration: seed={SEED}, N={N_PER_ARM}/arm, repeats={REPEATS}, |t|>{ALPHA_T}")
    print(f"{'effect(sigma)':>14} {'mean_|t|':>10} {'detect_rate':>12}")
    print("-" * 38)
    for delta in (0.0, 0.2, 0.3, 0.5, 1.0, 2.0):
        ts = []
        detected = 0
        for _ in range(REPEATS):
            a = [rng.gauss(0.0, 1.0) for _ in range(N_PER_ARM)]
            b = [rng.gauss(delta, 1.0) for _ in range(N_PER_ARM)]
            t = abs(welch_t(b, a))
            ts.append(t)
            if t > ALPHA_T:
                detected += 1
        print(f"{delta:>14.2f} {sum(ts)/len(ts):>10.2f} {detected:>4}/{REPEATS} ({100.0*detected/REPEATS:5.1f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
