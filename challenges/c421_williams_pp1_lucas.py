#!/usr/bin/env python3
"""
C421: Williams Pp1 Lucas (NRSA08)
=================================
Primitive : Williams p+1 factorization using Lucas sequences V_k(A) mod N
Technique : binary Lucas chain V_m(A) mod N for B-smooth m, then gcd(V_m - 2, N)
Target    : fixed-seed semiprimes with B-smooth (p+1), five seeds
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


def _lucas_v(a: int, k: int, n: int) -> int:
    v0, v1 = 2, a % n
    for bit in bin(k)[2:]:
        if bit == "0":
            v1 = (v0 * v1 - a) % n
            v0 = (v0 * v0 - 2) % n
        else:
            v0 = (v0 * v1 - a) % n
            v1 = (v1 * v1 - 2) % n
    return v0


def pp1_factor(n: int, bound: int = 300) -> int | None:
    if _is_prime(n):
        return None
    for a in range(3, 35, 2):
        v = a % n
        for p in range(2, bound + 1):
            if _is_prime(p):
                e = p
                while e * p <= bound:
                    e *= p
                v = _lucas_v(v, e, n)
                g = math.gcd(v - 2, n)
                if 1 < g < n:
                    return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10421)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        while True:
            p = 2 * (3 ** rng.randint(2, 5)) * (5 ** rng.randint(1, 3)) * (7 ** rng.randint(1, 2)) - 1
            if _is_prime(p):
                break
        q = _next_prime(rng.getrandbits(24) | (1 << 23))
        n = p * q
        g = pp1_factor(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(28) | (1 << 27))
        if pp1_factor(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C421 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C421 control had {ctrl_false_pos} false positives"
    print(f"C421 Williams p+1 Lucas: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
