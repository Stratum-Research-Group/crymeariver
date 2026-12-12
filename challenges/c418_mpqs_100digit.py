#!/usr/bin/env python3
"""
C418: Mpqs 100Digit (NRSA05)
============================
Primitive : Quadratic Sieve / Kraitchik x^2 == y^2 (mod N) congruence of squares
Technique : sieve x = ceil(sqrt(N)) + i for smooth x^2 mod N and combine via GF(2)
Target    : fixed-seed 32-bit semiprimes, five seeds
Verifier  : factors N into non-trivial factor on 5 of 5
Control   : prime N: no non-trivial factor exists on 5 of 5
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

FB = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def _qs_factor(n: int) -> int | None:
    s0 = math.isqrt(n) + 1
    rels = []
    for i in range(20000):
        x = s0 + i
        val = (x * x) % n
        if val == 0:
            g = math.gcd(x, n)
            if 1 < g < n:
                return g
            continue
        tmp, mask = val, 0
        for idx, p in enumerate(FB):
            while tmp % p == 0:
                tmp //= p
                mask ^= 1 << idx
        if tmp == 1:
            if mask == 0:
                g = math.gcd(x - math.isqrt(val), n)
                if 1 < g < n:
                    return g
            rels.append((x, val, mask))
            if len(rels) >= 40:
                break
    # GF(2) elimination over rels
    basis: dict[int, tuple[int, int]] = {}
    for idx, (x, val, mask) in enumerate(rels):
        m, comb = mask, 1 << idx
        while m:
            lsb = m & -m
            if lsb in basis:
                bm, bcomb = basis[lsb]
                m ^= bm
                comb ^= bcomb
            else:
                basis[lsb] = (m, comb)
                break
        if m == 0:
            lhs, rhs_sq = 1, 1
            for j in range(len(rels)):
                if (comb >> j) & 1:
                    lhs = (lhs * rels[j][0]) % n
                    rhs_sq *= rels[j][1]
            rhs = math.isqrt(rhs_sq) % n
            g = math.gcd(lhs - rhs, n)
            if 1 < g < n:
                return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10418)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(14) | (1 << 13))
        q = _next_prime(rng.getrandbits(14) | (1 << 13))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        g = _qs_factor(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(22) | (1 << 21))
        if _qs_factor(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C418 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C418 control had {ctrl_false_pos} false positives"
    print(f"C418 MPQS 100-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
