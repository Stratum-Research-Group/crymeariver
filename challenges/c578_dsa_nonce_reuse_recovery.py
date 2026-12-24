#!/usr/bin/env python3
"""
C578: Classic DSA (Z_p*) Nonce-Reuse Private Key Recovery
=========================================================
Demonstrates full private key recovery in classic finite-field DSA when two
distinct messages are signed with the same ephemeral nonce k:
  k = (h1 - h2) * (s1 - s2)^(-1) mod q
  x = (s1 * k - h1) * r^(-1) mod q
- Attack: `20/20` DSA private keys recovered from reused-nonce signature pairs.
- Control: `0/20` recovered when distinct random nonces are used.

Primitive : dsa nonce reuse recovery
Technique : C578: Classic DSA (Z_p*) Nonce-Reuse Private Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c578_dsa_nonce_reuse_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import random
from sympy import isprime, nextprime


def dsa_sign(p: int, q: int, g: int, x: int, k: int, msg: bytes) -> tuple[int, int, int]:
    h = int.from_bytes(hashlib.sha256(msg).digest(), "big") % q
    r = pow(g, k, p) % q
    s = (pow(k, -1, q) * (h + x * r)) % q
    return r, s, h


def recover_x(q: int, sig1: tuple[int, int, int], sig2: tuple[int, int, int]) -> int | None:
    r1, s1, h1 = sig1
    r2, s2, h2 = sig2
    if r1 != r2 or s1 == s2:
        return None
    k = ((h1 - h2) * pow(s1 - s2, -1, q)) % q
    return ((s1 * k - h1) * pow(r1, -1, q)) % q


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    distinct_ctrl = 0

    # Generate 160-bit prime q and 512-bit prime p = k*q + 1
    q = int(nextprime(rng.getrandbits(160) | (1 << 159)))
    mult = 1 << 352
    while not isprime(mult * q + 1):
        mult += 2
    p = mult * q + 1
    g = pow(2, mult, p)
    assert pow(g, q, p) == 1 and g > 1

    for i in range(trials):
        x = rng.randrange(2, q - 1)
        k1 = rng.randrange(2, q - 1)
        k2 = rng.randrange(2, q - 1)
        m1 = f"dsa-msg-A-{i}".encode()
        m2 = f"dsa-msg-B-{i}".encode()

        # Reused nonce k1
        sig1 = dsa_sign(p, q, g, x, k1, m1)
        sig2 = dsa_sign(p, q, g, x, k1, m2)
        if recover_x(q, sig1, sig2) == x:
            recovered += 1

        # Control: distinct nonces k1 != k2
        sig2_ctrl = dsa_sign(p, q, g, x, k2, m2)
        if recover_x(q, sig1, sig2_ctrl) == x:
            distinct_ctrl += 1

    print(f"c578_dsa_nonce_reuse_recovery: recovered={recovered}/{trials}, distinct_nonce_ctrl={distinct_ctrl}/{trials}")
    assert recovered == trials
    assert distinct_ctrl == 0
    return {"recovered": recovered, "distinct_ctrl": distinct_ctrl}


if __name__ == "__main__":
    main()
