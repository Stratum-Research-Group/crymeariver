#!/usr/bin/env python3
"""
C408: Generalized Fermat Factoring on Small-Ratio Primes (p ~ k*q)
==================================================================
When RSA primes satisfy `p ≈ k * q` for a small integer ratio `k` (here k=3),
standard Fermat factoring on `N = p*q` fails, but applying Fermat's method to
`k*N = p*(k*q)` factors `N` immediately because `|p - k*q|` is small:
- Attack: `10/10` 512-bit moduli with `p ≈ 3*q` factored via generalized Fermat.
- Control: `0/10` random-ratio 512-bit moduli factored in the same step budget.

Primitive : rsa fermat imbalanced shift
Technique : C408: Generalized Fermat Factoring on Small-Ratio Primes (p ~ k*q)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c408_rsa_fermat_imbalanced_shift.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def gen_fermat_factor(n: int, k: int, max_steps: int = 5000) -> int | None:
    kn = k * n
    a = math.isqrt(kn)
    if a * a < kn:
        a += 1
    for _ in range(max_steps):
        b2 = a * a - kn
        b = math.isqrt(b2)
        if b * b == b2:
            g = math.gcd(a - b, n)
            if 1 < g < n:
                return g
        a += 1
    return None


def main():
    rng = random.Random(2026)
    trials = 10
    factored = 0
    random_ctrl = 0

    for _ in range(trials):
        q = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        p = int(nextprime(3 * q + rng.randrange(2, 1 << 20)))
        n = p * q
        g = gen_fermat_factor(n, k=3, max_steps=5000)
        if g is not None and g in (p, q):
            factored += 1

        # Control: independent random primes
        pr = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        qr = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        nr = pr * qr
        gr = gen_fermat_factor(nr, k=3, max_steps=5000)
        if gr is not None and gr in (pr, qr):
            random_ctrl += 1

    print(f"c408_rsa_fermat_imbalanced_shift: factored={factored}/{trials} (k=3), random_ratio_ctrl={random_ctrl}/{trials}")
    assert factored == trials
    assert random_ctrl == 0
    return {"factored": factored, "random_ctrl": random_ctrl}


if __name__ == "__main__":
    main()
