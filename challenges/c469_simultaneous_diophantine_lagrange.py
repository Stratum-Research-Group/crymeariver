#!/usr/bin/env python3
"""
C469: Simultaneous Diophantine Lagrange (NCOP07)
================================================
Primitive : Simultaneous Diophantine approximation / rational reconstruction
Technique : 2D Gauss reduction on (M, 0), (a, 1) recovering small denominator q
Target    : fixed-seed 32-bit moduli M with 10-bit (p, q) rationals a = p/q mod M, five seeds
Verifier  : recovers exact denominator q on 5 of 5
Control   : uniform random residue mod M: Gauss reduction fails to match q on 5 of 5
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
    rng = seeded_rng(10469)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    m = (1 << 32) - 5
    for _ in range(trials):
        q = rng.randint(10, 500)
        p = rng.randint(10, 500)
        while math.gcd(p, q) != 1:
            p += 1
        a = (p * pow(q, -1, m)) % m
        u, _ = _gauss_2d((m, 0), (a, 1))
        if abs(u[1]) == q and abs(u[0]) == p:
            recovered += 1
        a_rand = rng.randrange(1, m)
        uc, _ = _gauss_2d((m, 0), (a_rand, 1))
        if abs(uc[1]) == q and abs(uc[0]) == p:
            ctrl_false_pos += 1
    assert recovered == trials, f"C469 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C469 control had {ctrl_false_pos} false positives"
    print(f"C469 Simultaneous Diophantine Lagrange: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
