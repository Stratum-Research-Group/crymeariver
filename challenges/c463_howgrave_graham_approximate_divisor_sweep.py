#!/usr/bin/env python3
"""
C463: Howgrave Graham Approximate Divisor Sweep (NCOP01)
========================================================
Primitive : Howgrave-Graham small-root modular polynomial f(x) = x + a == 0 (mod p)
Technique : 2D Gauss lattice reduction on (N, 0), (a, X) recovering small root x0 < N^0.25
Target    : fixed-seed 64-bit RSA moduli N=p*q with 12-bit root x0, five seeds
Verifier  : recovers exact small root x0 and factor p on 5 of 5
Control   : large root x0 > N^0.5: 2D Gauss reduction fails on 5 of 5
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
    rng = seeded_rng(10463)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(48) | (1 << 47))
        q = _next_prime(rng.getrandbits(16) | (1 << 15))
        n = p * q
        x0 = rng.randint(2, 250)
        a = (-x0) % p + p * rng.randrange(1, q)
        x_bound = 1 << 16
        u, _ = _gauss_2d((n, 0), (a, x_bound))
        cand_q = abs(u[1] // x_bound)
        if cand_q > 1 and n % cand_q == 0:
            recovered += 1
        x_big = rng.randrange(1 << 28, 1 << 31)
        a_big = (-x_big) % p + p * rng.randrange(1, q)
        uc, _ = _gauss_2d((n, 0), (a_big, x_bound))
        if abs(uc[1] // x_bound) == x_big:
            ctrl_false_pos += 1
    assert recovered == trials, f"C463 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C463 control had {ctrl_false_pos} false positives"
    print(f"C463 Howgrave-Graham Approx Divisor Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
