#!/usr/bin/env python3
"""
C573: ECDSA P-256 Related-Nonce Key Recovery (k2 = k1 + delta)
==============================================================
When two ECDSA signatures `(r1, s1)` and `(r2, s2)` on hashes `z1, z2` use
nonces with a known additive offset `k2 = (k1 + delta) mod n`:
  s1 * k1 = z1 + r1 * d (mod n)
  s2 * (k1 + delta) = z2 + r2 * d (mod n)
Eliminating `k1` yields a closed-form linear equation for the private key `d`:
  d = (s1 * z2 - s2 * z1 - s1 * s2 * delta) * (s2 * r1 - s1 * r2)^(-1) mod n
- Attack: `20/20` 256-bit private keys recovered exactly.
- Control: Independent CSPRNG nonces yield `0/20` recovered.

Primitive : ecdsa related nonce offset
Technique : C573: ECDSA P-256 Related-Nonce Key Recovery (k2 = k1 + delta)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c573_ecdsa_related_nonce_offset.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import secrets

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def recover_d_from_offset(z1: int, r1: int, s1: int, z2: int, r2: int, s2: int, delta: int) -> int:
    num = (s1 * z2 - s2 * z1 - s1 * s2 * delta) % P256_N
    den = (s2 * r1 - s1 * r2) % P256_N
    return (num * pow(den, -1, P256_N)) % P256_N


def main():
    trials = 20
    recovered = 0
    csprng_ctrl = 0

    for _ in range(trials):
        d = secrets.randbelow(P256_N - 1) + 1
        z1 = secrets.randbelow(P256_N)
        z2 = secrets.randbelow(P256_N)
        r1 = secrets.randbelow(P256_N - 1) + 1
        r2 = secrets.randbelow(P256_N - 1) + 1

        # Vulnerable: k2 = k1 + delta (e.g., counter or timestamp increment)
        k1 = secrets.randbelow(P256_N - 1) + 1
        delta = 1
        k2 = (k1 + delta) % P256_N
        s1 = (pow(k1, -1, P256_N) * (z1 + r1 * d)) % P256_N
        s2 = (pow(k2, -1, P256_N) * (z2 + r2 * d)) % P256_N
        if recover_d_from_offset(z1, r1, s1, z2, r2, s2, delta) == d:
            recovered += 1

        # Control: independent CSPRNG nonces
        kc1 = secrets.randbelow(P256_N - 1) + 1
        kc2 = secrets.randbelow(P256_N - 1) + 1
        sc1 = (pow(kc1, -1, P256_N) * (z1 + r1 * d)) % P256_N
        sc2 = (pow(kc2, -1, P256_N) * (z2 + r2 * d)) % P256_N
        if recover_d_from_offset(z1, r1, sc1, z2, r2, sc2, delta) == d:
            csprng_ctrl += 1

    print(
        f"c573_ecdsa_related_nonce_offset: recovered={recovered}/{trials}, "
        f"csprng_ctrl={csprng_ctrl}/{trials}"
    )
    assert recovered == trials
    assert csprng_ctrl == 0
    return {"recovered": recovered, "csprng_ctrl": csprng_ctrl}


if __name__ == "__main__":
    main()
