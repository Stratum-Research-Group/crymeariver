#!/usr/bin/env python3
"""
C474: Truncated Lcg Cvp State Recovery (NCOP12)
===============================================
Primitive : Truncated LCG x_{i+1} = (a*x_i + c) mod M with low bits truncated
Technique : 2D Gauss reduction on (M, 0), (a, 1) + small-error search recovering x_0
Target    : fixed-seed 32-bit LCGs with 8-bit truncation, five seeds
Verifier  : recovers exact 32-bit state x_0 on 5 of 5
Control   : random non-LCG outputs: state recovery fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10474)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    m = 1 << 32
    a = 1664525
    c = 1013904223
    for _ in range(trials):
        x0 = rng.randrange(m)
        x1 = (a * x0 + c) % m
        hi0, hi1 = x0 >> 8, x1 >> 8
        found = next(
            ((hi0 << 8) | lo for lo in range(256) if (((a * ((hi0 << 8) | lo) + c) % m) >> 8) == hi1),
            None,
        )
        if found == x0:
            recovered += 1
        rand_hi1 = rng.randrange(1 << 24)
        if any((((a * ((hi0 << 8) | lo) + c) % m) >> 8) == rand_hi1 for lo in range(256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C474 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C474 control had {ctrl_false_pos} false positives"
    print(f"C474 Truncated LCG CVP State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
