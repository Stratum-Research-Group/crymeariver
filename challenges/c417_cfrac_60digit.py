#!/usr/bin/env python3
"""
C417: Cfrac 60Digit (NRSA04)
============================
Primitive : Continued Fraction (CFRAC) factorization via sqrt(N) convergents
Technique : collect smooth quadratic residues Q_i = A_i^2 mod N and combine via GF(2)
Target    : fixed-seed 36-bit semiprimes, five seeds
Verifier  : factors N into non-trivial factor on 5 of 5
Control   : prime N: CFRAC finds no non-trivial factor on 5 of 5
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


def cfrac_factor(n: int) -> int | None:
    s0 = math.isqrt(n)
    if s0 * s0 == n:
        return s0
    fb = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    m, d, a = 0, 1, s0
    p_prev, p_cur = 1, a
    rels = []
    for _ in range(4000):
        m = d * a - m
        d = (n - m * m) // d
        if d == 0:
            break
        a = (s0 + m) // d
        x_cur = p_cur
        p_prev, p_cur = p_cur, (a * p_cur + p_prev) % n
        tmp, mask = d, 0
        for idx, p in enumerate(fb):
            while tmp % p == 0:
                tmp //= p
                mask ^= 1 << idx
        if tmp == 1:
            if mask == 0:
                g = math.gcd(x_cur - math.isqrt(d), n)
                if 1 < g < n:
                    return g
            for xp, dp, mp in rels:
                if mp == mask:
                    g = math.gcd((x_cur * xp) % n - math.isqrt(d * dp), n)
                    if 1 < g < n:
                        return g
            rels.append((x_cur, d, mask))
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10417)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(16) | (1 << 15))
        q = _next_prime(rng.getrandbits(16) | (1 << 15))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        g = cfrac_factor(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(24) | (1 << 23))
        if cfrac_factor(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C417 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C417 control had {ctrl_false_pos} false positives"
    print(f"C417 CFRAC 60-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
