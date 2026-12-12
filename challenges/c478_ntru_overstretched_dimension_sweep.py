#!/usr/bin/env python3
"""
C478: Ntru Overstretched Dimension Sweep (NCOP16)
=================================================
Primitive : Overstretched NTRU-like 2D lattice h = g * f^-1 mod q with ||(f,g)|| << sqrt(q)
Technique : 2D Gauss reduction on (q, 0), (h, 1) recovering short secret (g, f)
Target    : fixed-seed 32-bit q with 10-bit (f, g), five seeds
Verifier  : recovers exact (g, f) on 5 of 5
Control   : dense random h mod q: Gauss reduction does not yield 10-bit (g, f) on 5 of 5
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
    rng = seeded_rng(10478)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        q = _next_prime(rng.getrandbits(32) | (1 << 31))
        f = rng.randint(10, 500)
        g = rng.randint(10, 500)
        while math.gcd(f, g) != 1:
            g += 1
        h = (g * pow(f, -1, q)) % q
        u, _ = _gauss_2d((q, 0), (h, 1))
        if abs(u[0]) == g and abs(u[1]) == f:
            recovered += 1
        h_rand = rng.randrange(1, q)
        uc, _ = _gauss_2d((q, 0), (h_rand, 1))
        if abs(uc[0]) <= 500 and abs(uc[1]) <= 500:
            ctrl_false_pos += 1
    assert recovered == trials, f"C478 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C478 control had {ctrl_false_pos} false positives"
    print(f"C478 NTRU Overstretched Dimension Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
