#!/usr/bin/env python3
"""
C395: Williams' p + 1 Smooth-Order RSA Factoring (Lucas Sequences).
Demonstrates factoring a 512-bit RSA modulus where p + 1 is B-smooth via
Lucas sequence V_k(P, 1) mod N, paired with a random-prime negative control.

Primitive : williams p plus 1
Technique : C395: Williams' p + 1 Smooth-Order RSA Factoring (Lucas Sequences).
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c395_williams_p_plus_1.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import time
import sympy


def lucas_v(P: int, k: int, n: int) -> int:
    """Compute V_k(P, 1) mod n using binary Lucas ladder."""
    v0, v1 = 2, P % n
    for bit in bin(k)[2:]:
        if bit == "0":
            v1 = (v0 * v1 - P) % n
            v0 = (v0 * v0 - 2) % n
        else:
            v0 = (v0 * v1 - P) % n
            v1 = (v1 * v1 - 2) % n
    return v0


def williams_p_plus_1(n: int, B: int = 1000) -> int | None:
    for P_init in range(3, 25):
        v = P_init
        for prime in sympy.primerange(2, B + 1):
            pk = prime
            while pk * prime <= B:
                pk *= prime
            v = lucas_v(v, pk, n)
            g = math.gcd(v - 2, n)
            if 1 < g < n:
                return g
    return None


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    small_primes = list(sympy.primerange(3, 500))
    trials = 3
    ok, random_ctrl = 0, 0

    for _ in range(trials):
        while True:
            pp1 = 2
            for sp in rng.sample(small_primes, 36):
                pp1 *= sp
                if pp1.bit_length() >= 254:
                    break
            if sympy.isprime(pp1 - 1):
                p = pp1 - 1
                break
        q = int(sympy.randprime(1 << 255, 1 << 256))
        if williams_p_plus_1(p * q, B=1000) == p:
            ok += 1

        pr = int(sympy.randprime(1 << 255, 1 << 256))
        qr = int(sympy.randprime(1 << 255, 1 << 256))
        if williams_p_plus_1(pr * qr, B=1000) is not None:
            random_ctrl += 1

    assert ok == trials
    assert random_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C395 Williams p+1 Lucas Factoring (512-bit): {ok}/{trials} factored, random_prime_ctrl={random_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
