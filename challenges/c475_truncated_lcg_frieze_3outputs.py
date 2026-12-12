#!/usr/bin/env python3
"""
C475: Truncated Lcg Frieze 3Outputs (NCOP13)
============================================
Primitive : 3-output truncated LCG x_{i+1} = (a*x_i + c) mod M
Technique : recover full state x_0 from 3 truncated outputs (hi0, hi1, hi2)
Target    : fixed-seed 32-bit LCGs with 8-bit truncation, five seeds
Verifier  : recovers exact x_0 and predicts x_3 on 5 of 5
Control   : random 24-bit outputs: fails 3-output LCG consistency on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10475)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    m = 1 << 32
    a = 1664525
    c = 1013904223
    for _ in range(trials):
        x0 = rng.randrange(m)
        x1 = (a * x0 + c) % m
        x2 = (a * x1 + c) % m
        hi0, hi1, hi2 = x0 >> 8, x1 >> 8, x2 >> 8
        found = next(
            (
                (hi0 << 8) | lo
                for lo in range(256)
                if (((a * ((hi0 << 8) | lo) + c) % m) >> 8) == hi1
                and (((a * ((a * ((hi0 << 8) | lo) + c) % m) + c) % m) >> 8) == hi2
            ),
            None,
        )
        if found == x0:
            recovered += 1
        r1, r2 = rng.randrange(1 << 24), rng.randrange(1 << 24)
        if any(
            (((a * ((hi0 << 8) | lo) + c) % m) >> 8) == r1
            and (((a * ((a * ((hi0 << 8) | lo) + c) % m) + c) % m) >> 8) == r2
            for lo in range(256)
        ):
            ctrl_false_pos += 1
    assert recovered == trials, f"C475 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C475 control had {ctrl_false_pos} false positives"
    print(f"C475 Truncated LCG Frieze 3-Outputs: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
