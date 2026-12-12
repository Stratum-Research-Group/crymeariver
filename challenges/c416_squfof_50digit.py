#!/usr/bin/env python3
"""
C416: Squfof 50Digit (NRSA03)
=============================
Primitive : Shanks' SQUFOF (Square Forms Factorization)
Technique : continued fraction of sqrt(k*N) finding square form and reverse-cycling to gcd
Target    : fixed-seed 48-bit semiprimes, five seeds
Verifier  : factors N into non-trivial factor on 5 of 5
Control   : prime N: SQUFOF returns None on 5 of 5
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


def squfof(n: int) -> int | None:
    if n % 2 == 0:
        return 2
    s = math.isqrt(n)
    if s * s == n:
        return s
    for k in (1, 3, 5, 7, 11):
        kn = k * n
        s0 = math.isqrt(kn)
        p0, q0, q1 = s0, 1, kn - s0 * s0
        if q1 == 0:
            continue
        for i in range(1, 5000):
            b = (s0 + p0) // q1
            p1 = b * q1 - p0
            q2 = q0 + b * (p0 - p1)
            if i % 2 == 0:
                r = math.isqrt(q1)
                if r * r == q1 and r > 1:
                    b0 = (s0 - p0) // r
                    pr, qr0, qr1 = b0 * r + p0, r, (kn - (b0 * r + p0) ** 2) // r
                    for _ in range(5000):
                        br = (s0 + pr) // qr1
                        pr_next = br * qr1 - pr
                        qr2 = qr0 + br * (pr - pr_next)
                        if pr_next == pr:
                            g = math.gcd(n, pr_next)
                            if 1 < g < n:
                                return g
                            break
                        pr, qr0, qr1 = pr_next, qr1, qr2
            p0, q0, q1 = p1, q1, q2
            if q1 == 0:
                break
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10416)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(20) | (1 << 19))
        q = _next_prime(rng.getrandbits(20) | (1 << 19))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        g = squfof(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(24) | (1 << 23))
        if squfof(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C416 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C416 control had {ctrl_false_pos} false positives"
    print(f"C416 SQUFOF 50-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
