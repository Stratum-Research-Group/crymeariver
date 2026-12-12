#!/usr/bin/env python3
"""
C476: Bdd Enumeration Vs Babai (NCOP14)
=======================================
Primitive : Bounded Distance Decoding (BDD) / Babai rounding on 2D Gauss-reduced basis
Technique : reduce 2D basis (M, 0), (a, 1) and round target t = v + e to recover lattice point v
Target    : fixed-seed 32-bit 2D lattices with small error e, five seeds
Verifier  : recovers exact lattice point v on 5 of 5
Control   : large error e exceeding decoding radius: Babai rounding misses v on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c427_implicit_factorization_msb import _gauss_2d


def _babai_2d(u: tuple[int, int], v: tuple[int, int], t: tuple[int, int]) -> tuple[int, int]:
    det = u[0] * v[1] - u[1] * v[0]
    c1 = round((t[0] * v[1] - t[1] * v[0]) / det)
    c2 = round((u[0] * t[1] - u[1] * t[0]) / det)
    return (c1 * u[0] + c2 * v[0], c1 * u[1] + c2 * v[1])


def main() -> dict[str, int]:
    rng = seeded_rng(10476)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    m = 1000003
    for _ in range(trials):
        a = rng.randrange(2, m - 1)
        u, v = _gauss_2d((m, 0), (a, 1))
        pt = (3 * u[0] + 5 * v[0], 3 * u[1] + 5 * v[1])
        t_good = (pt[0] + 1, pt[1] - 1)
        if _babai_2d(u, v, t_good) == pt:
            recovered += 1
        t_bad = (pt[0] + 500000, pt[1] + 500000)
        if _babai_2d(u, v, t_bad) == pt:
            ctrl_false_pos += 1
    assert recovered == trials, f"C476 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C476 control had {ctrl_false_pos} false positives"
    print(f"C476 BDD Enumeration vs Babai: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
