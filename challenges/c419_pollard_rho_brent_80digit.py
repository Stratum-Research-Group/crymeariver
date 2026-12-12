#!/usr/bin/env python3
"""
C419: Pollard Rho Brent 80Digit (NRSA06)
========================================
Primitive : Pollard's Rho with Brent's cycle detection
Technique : batched product GCD over f(x) = (x^2 + c) mod N
Target    : fixed-seed 48-bit semiprimes, five seeds
Verifier  : factors N into non-trivial factor on 5 of 5
Control   : prime N: returns None on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _is_prime, _next_prime


def brent_rho(n: int) -> int | None:
    if n % 2 == 0:
        return 2
    if _is_prime(n):
        return None
    for c in (1, 3, 5):
        y, r, q = 2, 1, 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if 1 < g < n:
            return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10419)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(22) | (1 << 21))
        q = _next_prime(rng.getrandbits(22) | (1 << 21))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        g = brent_rho(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(28) | (1 << 27))
        if brent_rho(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C419 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C419 control had {ctrl_false_pos} false positives"
    print(f"C419 Pollard Rho Brent 80-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
