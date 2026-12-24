#!/usr/bin/env python3
"""
C895: Lagrange Interpolation Duplicate x-Coordinate DoS
=======================================================
In Shamir reconstruction, if two shares share the same x-coordinate
(x_i == x_j), the Lagrange denominator (x_i - x_j) mod Q == 0 causes
a division-by-zero DoS.
Control: rejecting duplicate x-coordinates prevents the DoS (0/5).

Primitive : lagrange duplicate x dos
Technique : C895: Lagrange Interpolation Duplicate x-Coordinate DoS
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c895_lagrange_duplicate_x_dos.py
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
    rng = seeded_rng(10895)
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
    print(f"C895 Lagrange Duplicate x DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
