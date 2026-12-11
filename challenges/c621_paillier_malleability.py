#!/usr/bin/env python3
"""
C621: Paillier Additive Homomorphic Malleability vs Authenticated Ciphertext.
Demonstrates computing E(m1 + m2) = E(m1) * E(m2) mod n^2 without the private
key on textbook Paillier, paired with an HMAC-SHA256 authenticated control.
"""

KIND = "attack"

import hashlib
import hmac
import math
import os
import random
import time
import sympy


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    p = int(sympy.randprime(1 << 127, 1 << 128))
    q = int(sympy.randprime(1 << 127, 1 << 128))
    n = p * q
    n2 = n * n
    lam = math.lcm(p - 1, q - 1)
    g = n + 1
    mu = pow((pow(g, lam, n2) - 1) // n, -1, n)

    def enc(m: int) -> int:
        r = rng.randrange(2, n - 1)
        return (pow(g, m, n2) * pow(r, n, n2)) % n2

    def dec(c: int) -> int:
        return (((pow(c, lam, n2) - 1) // n) * mu) % n

    mac_key = os.urandom(32)
    trials = 20
    ok_mall, auth_ctrl = 0, 0
    for _ in range(trials):
        m1 = rng.randrange(1, 10000)
        m2 = rng.randrange(1, 10000)
        c1, c2 = enc(m1), enc(m2)
        c_sum = (c1 * c2) % n2
        if dec(c_sum) == (m1 + m2) % n:
            ok_mall += 1

        # Negative control: HMAC over ciphertext rejects malleated c_sum
        tag1 = hmac.new(mac_key, c1.to_bytes(64, "big"), hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(mac_key, c_sum.to_bytes(64, "big"), hashlib.sha256).digest(), tag1):
            auth_ctrl += 1

    assert ok_mall == trials
    assert auth_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C621 Paillier Additive Malleability: {ok_mall}/{trials} forged E(m1+m2), hmac_ctrl={auth_ctrl}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
