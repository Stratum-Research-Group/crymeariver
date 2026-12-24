#!/usr/bin/env python3
"""
C394: Pollard's p - 1 Smooth-Prime RSA Factoring.
Demonstrates factoring a 512-bit RSA modulus where p - 1 is B-smooth (B = 10000)
in milliseconds, paired with a random-prime negative control.

Primitive : pollard p minus 1
Technique : C394: Pollard's p - 1 Smooth-Prime RSA Factoring.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c394_pollard_p_minus_1.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import time
import sympy


def pollard_p_minus_1(n: int, B: int = 10000) -> int | None:
    a = 2
    for prime in sympy.primerange(2, B + 1):
        pk = prime
        while pk * prime <= B:
            pk *= prime
        a = pow(a, pk, n)
        g = math.gcd(a - 1, n)
        if 1 < g < n:
            return g
    return None


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    small_primes = list(sympy.primerange(3, 500))
    trials = 5
    ok, random_ctrl = 0, 0

    for _ in range(trials):
        # Construct smooth p - 1 (~256-bit prime p) using distinct small primes
        while True:
            pm1 = 2
            for sp in rng.sample(small_primes, 36):
                pm1 *= sp
                if pm1.bit_length() >= 254:
                    break
            if sympy.isprime(pm1 + 1):
                p = pm1 + 1
                break
        q = int(sympy.randprime(1 << 255, 1 << 256))
        n = p * q
        if pollard_p_minus_1(n, B=1000) == p:
            ok += 1

        # Negative control: two random 256-bit primes
        pr = int(sympy.randprime(1 << 255, 1 << 256))
        qr = int(sympy.randprime(1 << 255, 1 << 256))
        if pollard_p_minus_1(pr * qr, B=1000) is not None:
            random_ctrl += 1

    assert ok == trials
    assert random_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C394 Pollard p-1 Smooth-Prime (512-bit): {ok}/{trials} factored, random_prime_ctrl={random_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
