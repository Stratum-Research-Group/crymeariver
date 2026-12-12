#!/usr/bin/env python3
"""
C435: Multiprime Unbalanced R4 (NRSA22)
=======================================
Primitive : 4-prime RSA modulus N = p1 * p2 * p3 * p4
Technique : Pollard-Rho Brent extracting all 4 prime factors of N
Target    : fixed-seed 4-prime 64-bit moduli (16-bit primes), five seeds
Verifier  : recovers all 4 prime factors on 5 of 5
Control   : prime modulus N: returns None on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _is_prime, _next_prime
from challenges.c419_pollard_rho_brent_80digit import brent_rho


def _factor_all(n: int) -> list[int]:
    if n <= 1:
        return []
    if _is_prime(n):
        return [n]
    g = brent_rho(n)
    if g is None:
        return [n]
    return sorted(_factor_all(g) + _factor_all(n // g))


def main() -> dict[str, int]:
    rng = seeded_rng(10435)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        primes = sorted(_next_prime(rng.getrandbits(16) | (1 << 15)) for _ in range(4))
        n = primes[0] * primes[1] * primes[2] * primes[3]
        if _factor_all(n) == primes:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(28) | (1 << 27))
        if brent_rho(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C435 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C435 control had {ctrl_false_pos} false positives"
    print(f"C435 Multiprime Unbalanced r=4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
