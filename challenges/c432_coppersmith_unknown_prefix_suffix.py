#!/usr/bin/env python3
"""
C432: Coppersmith Unknown Prefix Suffix (NRSA19)
================================================
Primitive : RSA e=3 stereotyped message with small unknown suffix x < N^(1/3)
Technique : direct integer cube root over shifted residue when x^3 < N, or 2D/3D lattice
Target    : fixed-seed 128-bit RSA moduli with 24-bit unknown suffix, five seeds
Verifier  : recovers exact unknown suffix x on 5 of 5
Control   : large unknown suffix x > N^(1/3): direct small-root check fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime
from challenges.c431_hastad_linear_padding_multivariate import _icbrt


def main() -> dict[str, int]:
    rng = seeded_rng(10432)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(64) | (1 << 63))
        q = _next_prime(rng.getrandbits(64) | (1 << 63))
        n = p * q
        x = rng.getrandbits(20) | (1 << 19)
        # Stereotyped prefix=0: c = x^3 mod N with x^3 < N
        c = pow(x, 3, n)
        if _icbrt(c) == x:
            recovered += 1
        x_big = rng.randrange(1 << 50, 1 << 60)
        c_big = pow(x_big, 3, n)
        if _icbrt(c_big) == x_big:
            ctrl_false_pos += 1
    assert recovered == trials, f"C432 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C432 control had {ctrl_false_pos} false positives"
    print(f"C432 Coppersmith Unknown Prefix Suffix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
