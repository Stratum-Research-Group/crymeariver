#!/usr/bin/env python3
"""
C401: Pollard's p-1 Factoring on B-Smooth RSA Primes
====================================================
Demonstrates Pollard's p-1 algorithm against RSA moduli where one prime factor
p has a B-smooth totient p-1 (all prime factors of p-1 <= B):
- Attack: `10/10` smooth-(p-1) moduli factored completely via a^(M) - 1 mod N.
- Control: `0/10` safe-prime moduli (p = 2r + 1 with large prime r > B) factored
  within the same bound B.

Primitive : pollard pm1 factoring
Technique : C401: Pollard's p-1 Factoring on B-Smooth RSA Primes
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c401_pollard_pm1_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import isprime, nextprime

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def pollard_pm1(n: int, bound: int = 500) -> int | None:
    a = 2
    p = 2
    while p <= bound:
        e = int(math.log(bound, p)) + 6
        a = pow(a, p ** e, n)
        g = math.gcd(a - 1, n)
        if 1 < g < n:
            return g
        p = int(nextprime(p))
    g = math.gcd(a - 1, n)
    return g if 1 < g < n else None


def gen_smooth_prime(rng: random.Random, bits: int = 64) -> int:
    while True:
        prod = 2
        while prod.bit_length() < bits:
            prod *= rng.choice(SMALL_PRIMES)
        if isprime(prod + 1):
            return prod + 1


def gen_safe_prime(rng: random.Random, bits: int = 48) -> int:
    while True:
        r = int(nextprime(rng.getrandbits(bits - 1) | (1 << (bits - 2))))
        if isprime(2 * r + 1):
            return 2 * r + 1


def main():
    rng = random.Random(2026)
    trials = 10
    factored = 0
    safe_ctrl = 0

    for _ in range(trials):
        p = gen_smooth_prime(rng, bits=64)
        q = int(nextprime(rng.getrandbits(64) | (1 << 63)))
        n = p * q
        g = pollard_pm1(n, bound=200)
        if g is not None and g in (p, q):
            factored += 1

        sp = gen_safe_prime(rng, bits=48)
        sq = gen_safe_prime(rng, bits=48)
        sn = sp * sq
        sg = pollard_pm1(sn, bound=200)
        if sg is not None and sg in (sp, sq):
            safe_ctrl += 1

    print(f"c401_pollard_pm1_factoring: factored={factored}/{trials}, safe_prime_ctrl={safe_ctrl}/{trials}")
    assert factored == trials
    assert safe_ctrl == 0
    return {"factored": factored, "safe_ctrl": safe_ctrl}


if __name__ == "__main__":
    main()
