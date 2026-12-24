#!/usr/bin/env python3
"""
C393: RSA-CRT Prime Recovery from Leaked d_p Only.
Demonstrates factoring N = p*q when only d_p = d mod (p-1) is leaked via
gcd(a^(e*d_p - 1) - 1, N) = p, paired with a random-d_p negative control.

Primitive : rsa leaked dp
Technique : C393: RSA-CRT Prime Recovery from Leaked d_p Only.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c393_rsa_leaked_dp.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import math
import random
import time
from cryptography.hazmat.primitives.asymmetric import rsa


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 10
    ok, random_ctrl = 0, 0

    for _ in range(trials):
        key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
        pub = key.public_key().public_numbers()
        priv = key.private_numbers()
        n, e, p, dp = pub.n, pub.e, priv.p, priv.dmp1

        # Since e*dp = 1 (mod p-1), a^(e*dp - 1) = 1 (mod p) for any a coprime to p
        a = rng.randrange(2, 1000)
        g = math.gcd(pow(a, e * dp - 1, n) - 1, n)
        if g == p:
            ok += 1

        # Negative control: random exponent dp_rand does not factor N
        dp_rand = rng.randrange(2, p - 1)
        g_ctrl = math.gcd(pow(a, e * dp_rand - 1, n) - 1, n)
        if 1 < g_ctrl < n:
            random_ctrl += 1

    assert ok == trials
    assert random_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C393 RSA-CRT Leaked d_p Factoring (1024-bit): {ok}/{trials} factored, random_dp_ctrl={random_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
