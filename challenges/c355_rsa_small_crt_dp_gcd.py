#!/usr/bin/env python3
"""
C355: RSA Small CRT Exponent (d_p) Factorization via Fermat-GCD Search
======================================================================
Demonstrates factoring RSA moduli when an implementation chooses a small
CRT exponent `d_p` (while keeping `d_q` large):
- Since `e * d_p = 1 + k * (p - 1)` for a small `k < e`, for a random base `a`,
  `a^{e * d_p - 1} ≡ 1 (mod p)` while `a^{e * d_p - 1} != 1 (mod q)`, so
  `gcd(a^{e * d_p} - a, N) = p` factors `N` without knowing `d_q` (`5/5`).
- Control: Full-size `d_p` (`d_p >= 2^20`) resists the small-`d_p` search (`0/5`).

Primitive : rsa small crt dp gcd
Technique : C355: RSA Small CRT Exponent (d_p) Factorization via Fermat-GCD Search
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c355_rsa_small_crt_dp_gcd.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(rng, bits: int = 32) -> int:
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c


def factor_small_dp(n: int, e: int, dp_max: int = 2048) -> int | None:
    a = 2
    ae = pow(a, e, n)
    cur = ae
    for _dp in range(1, dp_max):
        g = math.gcd((cur - a) % n, n)
        if 1 < g < n:
            return g
        cur = (cur * ae) % n
    return None


def main():
    rng = seeded_rng(264)
    trials = 5
    factored = 0
    full_dp_ctrl = 0

    for _ in range(trials):
        # Construct prime p with small d_p < 1024
        while True:
            dp = rng.randrange(17, 1024) | 1
            q = gen_prime(rng, 32)
            # Pick e and p such that e * dp ≡ 1 (mod p - 1)
            k = rng.randrange(2, 64)
            p_cand = (65537 * dp - 1) // k + 1 if (65537 * dp - 1) % k == 0 else 0
            if p_cand > (1 << 16) and is_prime(p_cand) and p_cand != q and math.gcd(65537, q - 1) == 1:
                p = p_cand
                break
        n = p * q
        g = factor_small_dp(n, 65537, dp_max=1025)
        if g is not None and n % g == 0 and 1 < g < n:
            factored += 1

        # Control: standard RSA primes with full-size d_p
        p2, q2 = gen_prime(rng, 32), gen_prime(rng, 32)
        while q2 == p2 or math.gcd(65537, (p2 - 1) * (q2 - 1)) != 1:
            p2, q2 = gen_prime(rng, 32), gen_prime(rng, 32)
        if factor_small_dp(p2 * q2, 65537, dp_max=1025) is not None:
            full_dp_ctrl += 1

    assert factored == trials
    assert full_dp_ctrl == 0
    print(f"c355_rsa_small_crt_dp_gcd: factored={factored}/{trials}, full_dp_ctrl={full_dp_ctrl}/{trials}")


if __name__ == "__main__":
    main()
