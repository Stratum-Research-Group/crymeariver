#!/usr/bin/env python3
"""
C409: RSA Wiener Continued-Fraction Recovery on 512-bit Small-d Keys
====================================================================
Recovers 512-bit RSA private exponents `d < (1/3) * N^(1/4)` directly from
`(e, N)` via continued-fraction convergents of `e / N`:
- Attack: `20/20` small-d 512-bit RSA keys recovered 100%.
- Control: `0/20` standard `e = 65537` 512-bit RSA keys recovered.

Primitive : rsa wiener small d 512
Technique : C409: RSA Wiener Continued-Fraction Recovery on 512-bit Small-d Keys
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c409_rsa_wiener_small_d_512.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def wiener_recover(e: int, n: int) -> int | None:
    num, den = e, n
    n0, n1, d0, d1 = 0, 1, 1, 0
    while den:
        q = num // den
        num, den = den, num - q * den
        k, d = q * n1 + n0, q * d1 + d0
        n0, n1, d0, d1 = n1, k, d1, d
        if k == 0 or (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        b = n - phi + 1
        disc = b * b - 4 * n
        if disc >= 0:
            r = math.isqrt(disc)
            if r * r == disc and (b + r) % 2 == 0:
                return d
    return None


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    std_ctrl = 0

    for _ in range(trials):
        p = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        q = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        while q == p:
            q = int(nextprime(q))
        n = p * q
        phi = (p - 1) * (q - 1)

        # Small d (~100 bits < 128 bits = 512/4)
        d = rng.getrandbits(100) | (1 << 99) | 1
        while math.gcd(d, phi) != 1:
            d += 2
        e = pow(d, -1, phi)
        if wiener_recover(e, n) == d:
            recovered += 1

        # Control: standard e = 65537 (full-size d)
        if math.gcd(65537, phi) == 1:
            d_std = pow(65537, -1, phi)
            if wiener_recover(65537, n) == d_std:
                std_ctrl += 1

    print(f"c409_rsa_wiener_small_d_512: recovered={recovered}/{trials}, std_e65537_ctrl={std_ctrl}/{trials}")
    assert recovered == trials
    assert std_ctrl == 0
    return {"recovered": recovered, "std_ctrl": std_ctrl}


if __name__ == "__main__":
    main()
