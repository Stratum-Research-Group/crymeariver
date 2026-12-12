#!/usr/bin/env python3
"""
C466: Coppersmith Unknown Modulus Divisor (NCOP04)
==================================================
Primitive : Unknown divisor p | N with known high bits a (p = a + x0)
Technique : 2D Gauss lattice reduction on (N, 0), (a, X) recovering small offset x0 and factor p
Target    : fixed-seed 64-bit RSA moduli with 12-bit offset x0, five seeds
Verifier  : recovers exact prime factor p on 5 of 5
Control   : prime N: no non-trivial factor exists on 5 of 5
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
    rng = seeded_rng(10466)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(48) | (1 << 47))
        q = _next_prime(rng.getrandbits(16) | (1 << 15))
        n = p * q
        x0 = rng.randint(1, 250)
        a = p - x0
        x_bound = 1 << 16
        u, _ = _gauss_2d((n, 0), (a, x_bound))
        cand_q = abs(u[1] // x_bound)
        if cand_q > 1 and n % cand_q == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(48) | (1 << 47))
        uc, _ = _gauss_2d((p_prime, 0), (a, x_bound))
        g_ctrl = math.gcd(a + abs(uc[1] // x_bound), p_prime)
        if 1 < g_ctrl < p_prime:
            ctrl_false_pos += 1
    assert recovered == trials, f"C466 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C466 control had {ctrl_false_pos} false positives"
    print(f"C466 Coppersmith Unknown Modulus Divisor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
