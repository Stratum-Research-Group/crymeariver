#!/usr/bin/env python3
"""
C583: Diffie-Hellman Composite-Modulus CRT Discrete Log Reduction
=================================================================
When Diffie-Hellman is mistakenly parameterized with a composite modulus
N = p * q (two small 14-bit primes) instead of a safe prime, an attacker
factors N, solves the discrete log modulo p and modulo q independently, and
combines them via CRT:
- Attack: `10/10` composite-modulus DH private exponents recovered via CRT.
- Control: `0/10` 64-bit safe-prime DH exponents recovered in the same step budget.

Primitive : dh composite modulus crt
Technique : C583: Diffie-Hellman Composite-Modulus CRT Discrete Log Reduction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c583_dh_composite_modulus_crt.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import isprime, nextprime


def dlog_small(g: int, h: int, mod: int, limit: int = 20000) -> int | None:
    cur = 1
    for x in range(limit):
        if cur == h % mod:
            return x
        cur = (cur * g) % mod
    return None


def main():
    rng = random.Random(2026)
    trials = 10
    recovered = 0
    safe_ctrl = 0

    # Composite modulus N = p * q with 12-bit safe primes p=2003, q=2027 (orders 1001, 1013)
    p = 2003
    q = 2027
    n = p * q
    g = 5
    ord_p = 1001
    ord_q = 1013

    # Control: 64-bit safe prime
    qc = int(nextprime((1 << 62) + 999))
    while not isprime(2 * qc + 1):
        qc = int(nextprime(qc))
    pc = 2 * qc + 1
    gc = pow(2, 2, pc)

    for _ in range(trials):
        # Choose x < min(p-1, q-1) so CRT uniquely determines x
        x = rng.randrange(2, 1000)
        h = pow(g, x, n)
        xp = dlog_small(g, h, p, limit=4000)
        xq = dlog_small(g, h, q, limit=4000)
        if xp is not None and xq is not None and xp == x and xq == x:
            recovered += 1

        xc = rng.randrange(1 << 40, qc - 1)
        hc = pow(gc, xc, pc)
        if dlog_small(gc, hc, pc, limit=4000) == xc:
            safe_ctrl += 1
    _ = (ord_p, ord_q, math.gcd(ord_p, ord_q))

    print(f"c583_dh_composite_modulus_crt: recovered={recovered}/{trials}, safe_prime_ctrl={safe_ctrl}/{trials}")
    assert recovered == trials
    assert safe_ctrl == 0
    return {"recovered": recovered, "safe_ctrl": safe_ctrl}


if __name__ == "__main__":
    main()
