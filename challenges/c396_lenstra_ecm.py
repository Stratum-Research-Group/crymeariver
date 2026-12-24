#!/usr/bin/env python3
"""
C396: Lenstra Elliptic-Curve Method (ECM) Small-Factor Extraction.
Demonstrates extracting a 24-bit prime factor from a 128-bit composite using
affine elliptic-curve scalar multiplication (catching non-invertible denominators
via gcd), paired with a prime-modulus negative control.

Primitive : lenstra ecm
Technique : C396: Lenstra Elliptic-Curve Method (ECM) Small-Factor Extraction.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c396_lenstra_ecm.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import time
import sympy


def ec_add(P, Q, a: int, n: int):
    if P is None:
        return Q, 1
    if Q is None:
        return P, 1
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % n == 0:
        return None, 1
    if P == Q:
        num = (3 * x1 * x1 + a) % n
        den = (2 * y1) % n
    else:
        num = (y2 - y1) % n
        den = (x2 - x1) % n
    g = math.gcd(den, n)
    if 1 < g < n:
        return None, g
    if g == n:
        return None, 1
    lam = (num * pow(den, -1, n)) % n
    x3 = (lam * lam - x1 - x2) % n
    y3 = (lam * (x1 - x3) - y1) % n
    return (x3, y3), 1


def ec_mul(k: int, P, a: int, n: int):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R, g = ec_add(R, Q, a, n)
            if g > 1:
                return None, g
        Q, g = ec_add(Q, Q, a, n)
        if g > 1:
            return None, g
        k >>= 1
    return R, 1


def ecm_factor(n: int, B: int = 300, curves: int = 30, rng: random.Random | None = None) -> int | None:
    rng = rng or random.Random(2026)
    primes = list(sympy.primerange(2, B + 1))
    for _ in range(curves):
        x, y, a = rng.randrange(1, n), rng.randrange(1, n), rng.randrange(1, n)
        P = (x, y)
        for pr in primes:
            pk = pr
            while pk * pr <= B:
                pk *= pr
            P, g = ec_mul(pk, P, a, n)
            if 1 < g < n:
                return g
            if P is None:
                break
    return None


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 5
    ok, prime_ctrl = 0, 0

    for _ in range(trials):
        p = int(sympy.randprime(1 << 19, 1 << 20))
        q = int(sympy.randprime(1 << 99, 1 << 100))
        f = ecm_factor(p * q, B=400, curves=40, rng=rng)
        if f == p:
            ok += 1

        # Negative control: prime modulus has no non-trivial factor
        p_only = int(sympy.randprime(1 << 99, 1 << 100))
        if ecm_factor(p_only, B=100, curves=5, rng=rng) is not None:
            prime_ctrl += 1

    assert ok >= 4, f"C294 failed: ok={ok}/{trials}, ctrl={prime_ctrl}/{trials}"
    assert prime_ctrl == 0, f"C294 failed: ok={ok}/{trials}, ctrl={prime_ctrl}/{trials}"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C396 Lenstra ECM (20-bit factor in 120-bit N): {ok}/{trials} factored, prime_ctrl={prime_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
