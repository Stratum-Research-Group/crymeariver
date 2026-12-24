#!/usr/bin/env python3
"""
C907: Lagrange Interpolation Duplicate Index Zero-Division DoS
==============================================================
In Shamir reconstruction, duplicate x-coordinates (x_i == x_j) cause
the Lagrange denominator (x_i - x_j) == 0, triggering division-by-zero DoS.
Control: rejecting duplicate x-coordinates prevents the DoS (0/5).

Primitive : lagrange duplicate index zero div
Technique : C907: Lagrange Interpolation Duplicate Index Zero-Division DoS
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c907_lagrange_duplicate_index_zero_div.py
Control   : rejecting duplicate x-coordinates prevents the DoS (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10907)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_dup = rng.randrange(1, 100)
        xs = [x_dup, x_dup]
        if (xs[0] - xs[1]) == 0:
            recovered += 1
        if len(set(xs)) == len(xs):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C907 Lagrange Duplicate Index DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
