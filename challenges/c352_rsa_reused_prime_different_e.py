#!/usr/bin/env python3
"""
C352: RSA Shared-Prime Cross-Key Private-Exponent Recovery
==========================================================
When two RSA keys `(N1, e1)` and `(N2, e2)` with distinct public exponents
`e1 != e2` accidentally share a prime factor `p`, `gcd(N1, N2) = p` immediately
recovers both private keys `d1` and `d2` and decrypts ciphertexts under `N2`:
- Attack: `20/20` ciphertexts under `N2` decrypted via shared-prime GCD.
- Control: `0/20` independent-prime key pairs yield a non-trivial GCD.

Primitive : rsa reused prime different e
Technique : C352: RSA Shared-Prime Cross-Key Private-Exponent Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c352_rsa_reused_prime_different_e.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    indep_ctrl = 0

    for _ in range(trials):
        p = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        while math.gcd(17, p - 1) != 1 or math.gcd(65537, p - 1) != 1:
            p = int(nextprime(p))
        q1 = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        q2 = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        while q2 == q1 or math.gcd(17, q2 - 1) != 1:
            q2 = int(nextprime(q2))
        n1, e1 = p * q1, 65537
        n2, e2 = p * q2, 17

        m = rng.randrange(2, n2 - 1)
        c2 = pow(m, e2, n2)
        g = math.gcd(n1, n2)
        if 1 < g < n2:
            q2_rec = n2 // g
            d2_rec = pow(e2, -1, (g - 1) * (q2_rec - 1))
            if pow(c2, d2_rec, n2) == m:
                recovered += 1

        # Control: independent prime p2 != p
        p2 = int(nextprime(rng.getrandbits(256) | (1 << 255)))
        n2_ctrl = p2 * q2
        if 1 < math.gcd(n1, n2_ctrl) < n2_ctrl:
            indep_ctrl += 1
        _ = e1

    print(f"c352_rsa_reused_prime_different_e: recovered={recovered}/{trials}, indep_ctrl={indep_ctrl}/{trials}")
    assert recovered == trials
    assert indep_ctrl == 0
    return {"recovered": recovered, "indep_ctrl": indep_ctrl}


if __name__ == "__main__":
    main()
