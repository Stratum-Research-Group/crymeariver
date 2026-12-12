#!/usr/bin/env python3
"""
C414: Fermat Imbalance 2Pow20 (NRSA01)
======================================
Primitive : RSA modulus N = p * q with close primes |p - q| < 2^20
Technique : Fermat's difference-of-squares factorization a^2 - N = b^2
Target    : fixed-seed 64-bit semiprimes with |p - q| < 2^12, five seeds
Verifier  : factors N into (p, q) in <= 2000 steps on 5 of 5
Control   : balanced primes |p - q| > 2^28: Fermat fails within 2000 steps on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _next_prime(n: int) -> int:
    n |= 1
    while not _is_prime(n):
        n += 2
    return n


def fermat_factor(n: int, max_steps: int = 2000) -> tuple[int, int] | None:
    a = math.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(max_steps):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        a += 1
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10414)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(32) | (1 << 31))
        q = _next_prime(p + rng.randrange(4, 512))
        n = p * q
        res = fermat_factor(n)
        if res is not None and res[0] * res[1] == n and min(res) > 1:
            recovered += 1
        p_bal = _next_prime(rng.getrandbits(32) | (1 << 31))
        q_bal = _next_prime((rng.getrandbits(32) | (1 << 31)) ^ (1 << 29))
        if abs(p_bal - q_bal) > (1 << 28) and fermat_factor(p_bal * q_bal) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C414 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C414 control had {ctrl_false_pos} false positives"
    print(f"C414 Fermat Imbalance 2^20: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
