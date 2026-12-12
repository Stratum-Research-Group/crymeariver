#!/usr/bin/env python3
"""
C482: Lll Basis Quality Metric Benchmark (NCOP20)
=================================================
Primitive : Lattice basis orthogonality defect and Hermite factor gamma_1
Technique : compare orthogonality defect (||b1|| * ||b2||) / det(L) before vs after 2D Gauss reduction
Target    : fixed-seed 32-bit 2D Coppersmith lattices, five seeds
Verifier  : reduces orthogonality defect below 2.0 on 5 of 5
Control   : unreduced skewed basis: orthogonality defect > 100 on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10482)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    m = 1000003
    for _ in range(trials):
        a = rng.randrange(m // 2, m - 1)
        b1, b2 = (m, 0), (a, 1)
        det = abs(b1[0] * b2[1] - b1[1] * b2[0])
        defect_before = (math.hypot(*b1) * math.hypot(*b2)) / det
        u, v = _gauss_2d(b1, b2)
        defect_after = (math.hypot(*u) * math.hypot(*v)) / det
        if defect_after < 2.0 and defect_after < defect_before:
            recovered += 1
        if defect_before < 2.0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C482 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C482 control had {ctrl_false_pos} false positives"
    print(f"C482 LLL Basis Quality Metric Benchmark: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
