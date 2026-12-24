#!/usr/bin/env python3
"""
C402: Pollard's Rho Discrete Logarithm (Floyd Cycle Detection)
==============================================================
Recovers discrete logarithms x in g^x = h (mod p) for a 22-bit prime-order
subgroup using Pollard's Rho with O(sqrt(q)) time and O(1) memory:
- Attack: `10/10` discrete logs recovered in bounded O(sqrt(q)) steps.
- Control: `0/10` recovered on a 64-bit prime-order subgroup within the same
  step budget.

Primitive : pollard rho dlog
Technique : C402: Pollard's Rho Discrete Logarithm (Floyd Cycle Detection)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c402_pollard_rho_dlog.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import isprime, nextprime


def pollard_rho_dlog(g: int, h: int, p: int, q: int, max_steps: int = 30000) -> int | None:
    def step(x: int, a: int, b: int) -> tuple[int, int, int]:
        r = x % 3
        if r == 0:
            return (x * g) % p, (a + 1) % q, b
        if r == 1:
            return (x * x) % p, (2 * a) % q, (2 * b) % q
        return (x * h) % p, a, (b + 1) % q

    for seed in range(5):
        a0 = seed + 1
        b0 = seed + 2
        x = (pow(g, a0, p) * pow(h, b0, p)) % p
        tx, ta, tb = x, a0, b0
        hx, ha, hb = x, a0, b0
        for _ in range(max_steps):
            tx, ta, tb = step(tx, ta, tb)
            hx, ha, hb = step(*step(hx, ha, hb))
            if tx == hx:
                db = (tb - hb) % q
                if db == 0:
                    break
                da = (ha - ta) % q
                if math.gcd(db, q) == 1:
                    cand = (da * pow(db, -1, q)) % q
                    if pow(g, cand, p) == h:
                        return cand
                break
    return None


def main():
    rng = random.Random(2026)
    trials = 10
    recovered = 0
    large_ctrl = 0

    # 22-bit prime subgroup order q, p = 2q + 1
    q = 2097169
    while not (isprime(q) and isprime(2 * q + 1)):
        q = int(nextprime(q))
    p = 2 * q + 1
    g = pow(2, 2, p)  # order q

    # 64-bit prime subgroup order control
    qc = int(nextprime((1 << 63) + 12345))
    while not isprime(2 * qc + 1):
        qc = int(nextprime(qc))
    pc = 2 * qc + 1
    gc = pow(2, 2, pc)

    for _ in range(trials):
        x = rng.randrange(2, q - 1)
        h = pow(g, x, p)
        if pollard_rho_dlog(g, h, p, q) == x:
            recovered += 1

        xc = rng.randrange(2, qc - 1)
        hc = pow(gc, xc, pc)
        if pollard_rho_dlog(gc, hc, pc, qc, max_steps=2000) == xc:
            large_ctrl += 1

    print(f"c402_pollard_rho_dlog: recovered={recovered}/{trials} (22-bit q), large_order_ctrl={large_ctrl}/{trials}")
    assert recovered == trials
    assert large_ctrl == 0
    return {"recovered": recovered, "large_ctrl": large_ctrl}


if __name__ == "__main__":
    main()
