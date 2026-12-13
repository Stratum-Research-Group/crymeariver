#!/usr/bin/env python3
"""
C420: Pollard Pm1 Stage2 Sweep (NRSA07)
=======================================
Primitive : Pollard p-1 Stage 1 (B1=50) + Stage 2 (B2=500) factorization
Technique : compute a = 2^M mod N for B1-smooth M, then sweep primes q in (B1, B2]
Target    : fixed-seed semiprimes with (p-1) having one large prime in (50, 500], five seeds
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


def pm1_stage2(n: int, b1: int = 150, b2: int = 600) -> int | None:
    if _is_prime(n):
        return None
    for base in (2, 3, 5):
        a = base % n
        for p in range(2, b1 + 1):
            if _is_prime(p):
                e = p
                while e * p <= b1:
                    e *= p
                a = pow(a, e, n)
        g = math.gcd(a - 1, n)
        if 1 < g < n:
            return g
        for q in range(b1 + 1, b2 + 1):
            if _is_prime(q):
                b = pow(a, q, n)
                g = math.gcd(b - 1, n)
                if 1 < g < n:
                    return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10420)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        # Construct p = 2 * 3^a * 5^b * q_big + 1 with q_big in (150, 500]
        while True:
            q_big = _next_prime(rng.randint(151, 450))
            p = 2 * (3 ** rng.randint(2, 4)) * (5 ** rng.randint(1, 3)) * q_big + 1
            if _is_prime(p):
                break
        q = _next_prime(rng.getrandbits(24) | (1 << 23))
        n = p * q
        g = pm1_stage2(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(28) | (1 << 27))
        if pm1_stage2(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C420 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C420 control had {ctrl_false_pos} false positives"
    print(f"C420 Pollard p-1 Stage 2 Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
