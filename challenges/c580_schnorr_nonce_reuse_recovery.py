#!/usr/bin/env python3
"""
C580: Schnorr Signature Nonce-Reuse Private Key Recovery
========================================================
In Schnorr signatures (R = k*G, e = H(R || m), s = k + e*x mod q), reusing the
same ephemeral nonce k across two distinct messages m1 != m2 produces identical
R and distinct challenges e1 != e2, exposing the private key x directly:
  x = (s1 - s2) * (e1 - e2)^(-1) mod q
- Attack: `20/20` Schnorr private keys recovered from reused-nonce pairs.
- Control: `0/20` recovered when distinct random nonces k1 != k2 are used.

Primitive : schnorr nonce reuse recovery
Technique : C580: Schnorr Signature Nonce-Reuse Private Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c580_schnorr_nonce_reuse_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import random
from sympy import isprime, nextprime


def schnorr_sign(p: int, q: int, g: int, x: int, k: int, msg: bytes) -> tuple[int, int, int]:
    r = pow(g, k, p)
    e = int.from_bytes(hashlib.sha256(r.to_bytes(64, "big") + msg).digest(), "big") % q
    s = (k + e * x) % q
    return r, e, s


def recover_x(q: int, sig1: tuple[int, int, int], sig2: tuple[int, int, int]) -> int | None:
    r1, e1, s1 = sig1
    r2, e2, s2 = sig2
    if r1 != r2 or e1 == e2:
        return None
    return ((s1 - s2) * pow(e1 - e2, -1, q)) % q


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    distinct_ctrl = 0

    q = int(nextprime(rng.getrandbits(160) | (1 << 159)))
    mult = 1 << 352
    while not isprime(mult * q + 1):
        mult += 2
    p = mult * q + 1
    g = pow(2, mult, p)

    for i in range(trials):
        x = rng.randrange(2, q - 1)
        k1 = rng.randrange(2, q - 1)
        k2 = rng.randrange(2, q - 1)
        m1 = f"schnorr-A-{i}".encode()
        m2 = f"schnorr-B-{i}".encode()

        sig1 = schnorr_sign(p, q, g, x, k1, m1)
        sig2 = schnorr_sign(p, q, g, x, k1, m2)
        if recover_x(q, sig1, sig2) == x:
            recovered += 1

        sig2_ctrl = schnorr_sign(p, q, g, x, k2, m2)
        if recover_x(q, sig1, sig2_ctrl) == x:
            distinct_ctrl += 1

    print(f"c580_schnorr_nonce_reuse_recovery: recovered={recovered}/{trials}, distinct_nonce_ctrl={distinct_ctrl}/{trials}")
    assert recovered == trials
    assert distinct_ctrl == 0
    return {"recovered": recovered, "distinct_ctrl": distinct_ctrl}


if __name__ == "__main__":
    main()
