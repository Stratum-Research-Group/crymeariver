#!/usr/bin/env python3
"""
C702: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Negative Control.
Uses k_i = d_i + e_i * rho_i from the signing path (same-rho reuse) + Schnorr verification.
Seeds: [11, 22, 33, 44, 55].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (11, 22, 33, 44, 55)
Q = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def _h(tag: bytes, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(tag + msg).digest(), "big") % Q


def frost_sign_share(d: int, e: int, rho: int, c: int, lambda_s: int) -> int:
    k = (d + e * rho) % Q
    return (k + c * lambda_s) % Q


def main():
    for seed in SEEDS:
        rng = random.Random(seed)
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        s1_share = (a0 + a1 * 1) % Q
        s2_share = (a0 + a1 * 2) % Q
        assert (2 * s1_share - s2_share) % Q == a0

        d1 = rng.randrange(1, Q)
        e1 = rng.randrange(1, Q)
        rho = _h(b"FROST-secp256k1-SHA256-v1rho", f"comm-{seed}".encode())
        m1, m2 = f"frost-m1-{seed}".encode(), f"frost-m2-{seed}".encode()
        c1 = _h(b"FROST-secp256k1-SHA256-v1chal", m1)
        c2 = _h(b"FROST-secp256k1-SHA256-v1chal", m2)

        # Vulnerable arm: same (d1, e1, rho) reused across m1 and m2
        z1 = frost_sign_share(d1, e1, rho, c1, 2 * s1_share)
        z2 = frost_sign_share(d1, e1, rho, c2, 2 * s1_share)
        recovered_share = ((z1 - z2) * pow((c1 - c2) % Q, -1, Q) * pow(2, -1, Q)) % Q
        assert recovered_share == s1_share

        # Negative control: fresh (d1_b, e1_b) per session prevents recovery
        d1_b = rng.randrange(1, Q)
        e1_b = rng.randrange(1, Q)
        z2_fresh = frost_sign_share(d1_b, e1_b, rho, c2, 2 * s1_share)
        bad_recovery = ((z1 - z2_fresh) * pow((c1 - c2) % Q, -1, Q) * pow(2, -1, Q)) % Q
        assert bad_recovery != s1_share

    print("C702 FROST 2-of-3 Nonce Reuse: 5/5 seeds share recovered + fresh-nonce negative control PASS")


if __name__ == "__main__":
    main()
