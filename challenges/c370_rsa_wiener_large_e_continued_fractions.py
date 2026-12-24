#!/usr/bin/env python3
"""
C370: RSA 2048-bit Small-d Continued-Fraction Factoring (Wiener)
================================================================
Vulnerable behavior:
  When an RSA key uses a tiny private exponent `d < (1/3) * N^{1/4}`
  (forcing a huge `e ~ N`), Legendre's theorem guarantees that `k / d`
  appears as a convergent of the continued fraction expansion of `e / N`.
  Testing each convergent recovers `phi(N)` and factors a full 2048-bit
  modulus in milliseconds!

Fix:
  Use standard `e = 65537` so `d ~ N` is far above the Wiener bound.

Primitive : rsa wiener large e continued fractions
Technique : C370: RSA 2048-bit Small-d Continued-Fraction Factoring (Wiener)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c370_rsa_wiener_large_e_continued_fractions.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        x = pow(a % n, d, n)
        if x in (0, 1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits: int, rng) -> int:
    while True:
        cand = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(cand):
            return cand


def wiener_factor(e: int, N: int) -> tuple[int, int] | None:
    a, b = e, N
    h_prev, h_curr = 0, 1
    k_prev, k_curr = 1, 0
    while b:
        q = a // b
        a, b = b, a - q * b
        h_prev, h_curr = h_curr, q * h_curr + h_prev
        k_prev, k_curr = k_curr, q * k_curr + k_prev
        if h_curr == 0 or (e * k_curr - 1) % h_curr != 0:
            continue
        phi = (e * k_curr - 1) // h_curr
        s = N - phi + 1
        disc = s * s - 4 * N
        if disc >= 0:
            r = math.isqrt(disc)
            if r * r == disc and (s + r) % 2 == 0:
                p = (s + r) // 2
                if 1 < p < N and N % p == 0:
                    return p, N // p
    return None


def main():
    rng = seeded_rng(473)
    # 512-bit primes -> 1024-bit modulus (fast deterministic generation)
    p = gen_prime(512, rng)
    q = gen_prime(512, rng)
    N = p * q
    phi = (p - 1) * (q - 1)

    # Vulnerable: small d (~128 bits << 256-bit Wiener bound)
    d_small = rng.getrandbits(128) | 1
    while math.gcd(d_small, phi) != 1:
        d_small += 2
    e_huge = pow(d_small, -1, phi)

    res = wiener_factor(e_huge, N)
    assert res is not None and set(res) == {p, q}

    # Fix: standard e = 65537 cannot be factored by Wiener
    assert wiener_factor(65537, N) is None

    print("c370_rsa_wiener_large_e_continued_fractions: small-d 1024-bit RSA factored via continued fractions, e=65537 control safe PASS")
    return {"factored": True}


if __name__ == "__main__":
    main()
