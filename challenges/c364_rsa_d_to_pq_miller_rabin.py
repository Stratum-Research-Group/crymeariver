#!/usr/bin/env python3
"""
C364: RSA Factoring `(N, e, d) -> (p, q)` via Miller-Rabin Square-Root Extraction
=================================================================================
Demonstrates why leaking the RSA private exponent `d` is equivalent to factoring
`N = p * q` (and why `(N, e, d)` can NEVER be safely shared across users):
- Writing `e * d - 1 = 2^s * t` (odd `t`) and testing random bases `a^t mod N`
  finds a non-trivial square root of `1 mod N` (`x != ±1, x^2 ≡ 1 mod N`),
  extracting `p = gcd(x - 1, N)` in O(log N) steps (`10/10` factored).
- Control: Without `d` (only public `(N, e)` known), random bases yield `0/10`
  non-trivial factors.

Primitive : rsa d to pq miller rabin
Technique : C364: RSA Factoring `(N, e, d) -> (p, q)` via Miller-Rabin Square-Root Extraction
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c364_rsa_d_to_pq_miller_rabin.py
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
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def factor_from_d(n: int, e: int, d: int, rng) -> tuple[int, int] | None:
    k = e * d - 1
    t = k
    s = 0
    while t % 2 == 0:
        t //= 2
        s += 1
    for _ in range(40):
        a = rng.randrange(2, n - 1)
        g = math.gcd(a, n)
        if 1 < g < n:
            return g, n // g
        x = pow(a, t, n)
        if x in (1, n - 1):
            continue
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1:
                p = math.gcd(x - 1, n)
                if 1 < p < n:
                    return p, n // p
                break
            x = y
    return None


def main():
    rng = seeded_rng(357)
    trials = 10
    factored_with_d = 0
    factored_public_only = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 28), gen_prime(rng, 28)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n, e = p * q, 65537
        d = pow(e, -1, (p - 1) * (q - 1))

        res = factor_from_d(n, e, d, rng)
        if res is not None and math.prod(res) == n and 1 < res[0] < n:
            factored_with_d += 1

        # Control: without d, random GCD guesses fail
        if any(1 < math.gcd(rng.randrange(2, n - 1), n) < n for _ in range(40)):
            factored_public_only += 1

    assert factored_with_d == trials
    assert factored_public_only == 0
    print(f"c364_rsa_d_to_pq_miller_rabin: factored_with_d={factored_with_d}/{trials}, public_only_ctrl={factored_public_only}/{trials}")


if __name__ == "__main__":
    main()
