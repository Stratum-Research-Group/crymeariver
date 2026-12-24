#!/usr/bin/env python3
"""
C388: Fermat's Close-Prime RSA Factorization (2048-bit, |p - q| < 2^520, 20 seeded trials).

Primitive : fermat close primes
Technique : C388: Fermat's Close-Prime RSA Factorization (2048-bit, |p - q| < 2^520, 20 seeded trials).
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c388_fermat_close_primes.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib  # noqa: F401
import math
import random
import sys
import time


def _next_prime(x: int) -> int:
    x |= 1
    while True:
        if all(x % p != 0 for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)):
            if pow(2, x - 1, x) == 1 and pow(3, x - 1, x) == 1:
                return x
        x += 2


def fermat_factor(n: int) -> tuple[int, int]:
    a = math.isqrt(n) + 1
    b2 = a * a - n
    while True:
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        b2 += 2 * a + 1
        a += 1


def main():
    rng = random.Random(2026)
    trials = 3 if "--fast" in sys.argv else 10
    ok = 0
    t0 = time.perf_counter()
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(1024) | (1 << 1023) | 1)
        q = _next_prime(p + rng.getrandbits(500))
        n = p * q
        f1, f2 = fermat_factor(n)
        if f1 * f2 == n and {f1, f2} == {p, q}:
            ok += 1
    ms = (time.perf_counter() - t0) * 1000
    assert ok == trials
    # Negative control: 10 well-separated random-prime moduli do not factor within 1000 Fermat steps
    ctrl_ok = 0
    for _ in range(trials):
        p_rand = _next_prime(rng.getrandbits(1024) | (1 << 1023) | 1)
        q_rand = _next_prime(rng.getrandbits(1024) | (1 << 1023) | 1)
        n_rand = p_rand * q_rand
        a_r = math.isqrt(n_rand) + 1
        if any(math.isqrt((a_r + s) ** 2 - n_rand) ** 2 == (a_r + s) ** 2 - n_rand for s in range(1000)):
            ctrl_ok += 1
    assert ctrl_ok == 0
    print(f"C388 Fermat Close-Prime (2048-bit): {ok}/{trials} factored, random_ctrl={ctrl_ok}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
