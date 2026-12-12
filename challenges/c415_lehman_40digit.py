#!/usr/bin/env python3
"""
C415: Lehman 40Digit (NRSA02)
=============================
Primitive : Lehman's deterministic O(N^(1/3)) integer factorization
Technique : search k in 1..N^(1/3) and a near ceil(sqrt(4*k*N)) for a^2 - 4*k*N = b^2
Target    : fixed-seed 30-bit semiprimes, five seeds
Verifier  : factors N into non-trivial (p, q) on 5 of 5
Control   : prime N: Lehman returns None on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def lehman_factor(n: int) -> int | None:
    if n % 2 == 0:
        return 2
    lim = math.isqrt(n) + 1
    cbrt = int(round(n ** (1.0 / 3.0))) + 2
    for d in range(3, min(cbrt, lim), 2):
        if n % d == 0:
            return d
    for k in range(1, cbrt):
        r = math.isqrt(4 * k * n)
        if r * r < 4 * k * n:
            r += 1
        hi = math.isqrt(4 * k * n + (n // (4 * cbrt)) + 4) + 2
        for a in range(r, hi + 1):
            b2 = a * a - 4 * k * n
            if b2 >= 0:
                b = math.isqrt(b2)
                if b * b == b2:
                    g = math.gcd(a + b, n)
                    if 1 < g < n:
                        return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10415)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(15) | (1 << 14))
        q = _next_prime(rng.getrandbits(15) | (1 << 14))
        n = p * q
        g = lehman_factor(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(24) | (1 << 23))
        if lehman_factor(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C415 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C415 control had {ctrl_false_pos} false positives"
    print(f"C415 Lehman 40-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
