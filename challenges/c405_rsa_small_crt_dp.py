#!/usr/bin/env python3
"""
C405: RSA Small CRT Exponent (dp) Factoring Attack
==================================================
When an RSA implementation chooses a small CRT exponent dp (e.g., dp < 2^14)
to speed up signing, an attacker can brute-force dp directly via
gcd(a^(e*dp) - a, N) = p without knowing e*dp mod (p-1):
- Attack: `10/10` small-dp RSA moduli factored completely.
- Control: `0/10` full-size-dp RSA moduli factored within the same bound.

Primitive : rsa small crt dp
Technique : C405: RSA Small CRT Exponent (dp) Factoring Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c405_rsa_small_crt_dp.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def factor_small_dp(n: int, e: int, max_dp: int = 1 << 14) -> int | None:
    a = 2
    base = pow(a, e, n)
    cur = base
    for _dp in range(1, max_dp):
        g = math.gcd(cur - a, n)
        if 1 < g < n:
            return g
        cur = (cur * base) % n
    return None


def main():
    rng = random.Random(2026)
    trials = 10
    factored = 0
    full_dp_ctrl = 0
    e = 65537

    for _ in range(trials):
        # Construct prime p where dp = e^-1 mod (p-1) is small (< 2^14)
        dp_small = rng.randrange(3, 1 << 13) | 1
        # Choose k such that p = (e * dp_small - 1) // k + 1 is a large prime
        prod = e * dp_small - 1
        # Find a small odd divisor k or construct directly with small e=17
        # Use e_small = 65537? Better: pick p-1 = 2 * r where dp_small < 2^14 and e = dp_small^-1 mod (p-1)
        p = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        q = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        while math.gcd(dp_small, p - 1) != 1 or math.gcd(dp_small, q - 1) != 1:
            dp_small += 2
        e_vuln = pow(dp_small, -1, p - 1)
        n = p * q
        g = factor_small_dp(n, e_vuln, max_dp=1 << 14)
        if g is not None and g in (p, q):
            factored += 1

        # Control: standard e=65537 with full-size random dp
        gc = factor_small_dp(n, e, max_dp=1 << 14)
        if gc is not None and gc in (p, q):
            full_dp_ctrl += 1
        _ = prod

    print(f"c405_rsa_small_crt_dp: factored={factored}/{trials}, full_dp_ctrl={full_dp_ctrl}/{trials}")
    assert factored == trials
    assert full_dp_ctrl == 0
    return {"factored": factored, "full_dp_ctrl": full_dp_ctrl}


if __name__ == "__main__":
    main()
