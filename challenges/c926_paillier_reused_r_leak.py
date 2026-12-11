#!/usr/bin/env python3
"""
C658: Paillier Encryption Reused-Randomness Plaintext-Difference Leak
=====================================================================
In Paillier encryption E(m, r) = (1 + m*n) * r^n mod n^2, reusing the same
randomness r for two ciphertexts c1 = E(m1, r) and c2 = E(m2, r) allows any
eavesdropper without the private key to recover (m1 - m2) mod n directly:
  c1 * c2^(-1) mod n^2 = 1 + (m1 - m2) * n mod n^2
- Attack: `20/20` exact plaintext differences recovered without the private key.
- Control: `0/20` recovered when fresh random r1 != r2 are used per encryption.
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def paillier_enc(m: int, r: int, n: int) -> int:
    n2 = n * n
    return ((1 + m * n) * pow(r, n, n2)) % n2


def recover_diff(c1: int, c2: int, n: int) -> int | None:
    n2 = n * n
    ratio = (c1 * pow(c2, -1, n2)) % n2
    if (ratio - 1) % n != 0:
        return None
    return ((ratio - 1) // n) % n


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    fresh_r_ctrl = 0

    p = int(nextprime(rng.getrandbits(128) | (1 << 127)))
    q = int(nextprime(rng.getrandbits(128) | (1 << 127)))
    n = p * q

    for _ in range(trials):
        m1 = rng.randrange(1, n)
        m2 = rng.randrange(1, n)
        true_diff = (m1 - m2) % n

        r1 = rng.randrange(2, n - 1)
        while math.gcd(r1, n) != 1:
            r1 += 1
        r2 = rng.randrange(2, n - 1)
        while math.gcd(r2, n) != 1 or r2 == r1:
            r2 += 1

        # Reused randomness r1
        c1 = paillier_enc(m1, r1, n)
        c2 = paillier_enc(m2, r1, n)
        if recover_diff(c1, c2, n) == true_diff:
            recovered += 1

        # Control: fresh randomness r2 != r1
        c2_fresh = paillier_enc(m2, r2, n)
        if recover_diff(c1, c2_fresh, n) == true_diff:
            fresh_r_ctrl += 1

    print(f"c926_paillier_reused_r_leak: recovered={recovered}/{trials}, fresh_r_ctrl={fresh_r_ctrl}/{trials}")
    assert recovered == trials
    assert fresh_r_ctrl == 0
    return {"recovered": recovered, "fresh_r_ctrl": fresh_r_ctrl}


if __name__ == "__main__":
    main()
