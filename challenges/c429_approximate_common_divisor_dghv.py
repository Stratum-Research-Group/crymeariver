#!/usr/bin/env python3
"""
C429: Approximate Common Divisor Dghv (NRSA16)
==============================================
Primitive : DGHV Approximate Common Divisor (ACD): x_i = p * q_i + r_i
Technique : 2D Gauss lattice reduction on (x0, x1) recovering small noise (r0, r1) and secret p
Target    : fixed-seed 40-bit p with 12-bit noise r_i, five seeds
Verifier  : recovers exact secret p on 5 of 5
Control   : uniform random integers: Gauss reduction fails to recover p on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10429)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(40) | (1 << 39))
        q0 = rng.getrandbits(20) | (1 << 19)
        q1 = rng.getrandbits(20) | (1 << 19)
        import math
        while math.gcd(q0, q1) != 1:
            q1 += 1
        r0 = rng.randint(1, 1 << 12)
        r1 = rng.randint(1, 1 << 12)
        x0 = p * q0 + r0
        x1 = p * q1 + r1
        w = 1 << 12
        u, _ = _gauss_2d((x0, 0), (x1, w))
        cand_q0 = abs(u[1] // w)
        if cand_q0 > 0 and abs(round(x0 / cand_q0)) == p:
            recovered += 1
        rx0 = rng.getrandbits(60)
        rx1 = rng.getrandbits(60)
        uc, _ = _gauss_2d((rx0, 0), (rx1, w))
        cq = abs(uc[1] // w)
        if cq > 0 and abs(round(rx0 / cq)) == p:
            ctrl_false_pos += 1
    assert recovered == trials, f"C429 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C429 control had {ctrl_false_pos} false positives"
    print(f"C429 Approximate Common Divisor DGHV: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
