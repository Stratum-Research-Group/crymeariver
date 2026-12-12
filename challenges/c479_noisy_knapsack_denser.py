#!/usr/bin/env python3
"""
C479: Noisy Knapsack Denser (NCOP17)
====================================
Primitive : Noisy superincreasing knapsack s = sum(b_i * w_i) + e
Technique : greedy decoding tolerant to bounded noise |e| < min(w_i) / 4
Target    : fixed-seed 16-element superincreasing knapsacks with bounded noise, five seeds
Verifier  : recovers exact 16-bit vector b on 5 of 5
Control   : large noise |e| > w_0: greedy decoding fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _decode_noisy(w: list[int], s: int) -> list[int]:
    rec = [0] * len(w)
    rem = s
    margin = w[0] // 4
    for i in range(len(w) - 1, -1, -1):
        if rem + margin >= w[i]:
            rec[i] = 1
            rem -= w[i]
    return rec


def main() -> dict[str, int]:
    rng = seeded_rng(10479)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        w = []
        acc = 0
        for _i in range(16):
            wi = acc + rng.randint(16, 32)
            w.append(wi)
            acc += wi
        bits = [rng.randrange(2) for _ in range(16)]
        noise = rng.randint(0, w[0] // 4 - 1)
        s = sum(b * wi for b, wi in zip(bits, w)) + noise
        if _decode_noisy(w, s) == bits:
            recovered += 1
        s_bad = sum(b * wi for b, wi in zip(bits, w)) + w[0] * 2
        if _decode_noisy(w, s_bad) == bits:
            ctrl_false_pos += 1
    assert recovered == trials, f"C479 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C479 control had {ctrl_false_pos} false positives"
    print(f"C479 Noisy Knapsack Denser: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
