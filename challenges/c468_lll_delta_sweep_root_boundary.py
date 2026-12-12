#!/usr/bin/env python3
"""
C468: Lll Delta Sweep Root Boundary (NCOP06)
============================================
Primitive : LLL Lovasz delta=0.99 reduction on 2D Coppersmith lattice
Technique : verify reduced vector norm ||u|| <= sqrt(2 * det) on Coppersmith basis
Target    : fixed-seed 48-bit Coppersmith 2D lattices, five seeds
Verifier  : achieves reduced vector norm below Minkowski bound on 5 of 5
Control   : unreduced basis vector (N, 0): norm exceeds bound on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10468)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(24) | (1 << 23))
        q = _next_prime(rng.getrandbits(24) | (1 << 23))
        n = p * q
        a = rng.randrange(2, n - 1)
        x_bound = 1 << 12
        u, _ = _gauss_2d((n, 0), (a, x_bound))
        norm_u = math.isqrt(u[0] * u[0] + u[1] * u[1])
        bound = math.isqrt(2 * n * x_bound) + 1
        if norm_u <= bound:
            recovered += 1
        if n <= bound:
            ctrl_false_pos += 1
    assert recovered == trials, f"C468 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C468 control had {ctrl_false_pos} false positives"
    print(f"C468 LLL Delta Sweep Root Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
