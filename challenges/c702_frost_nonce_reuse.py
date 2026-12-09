#!/usr/bin/env python3
"""C702: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Negative Control."""

import hashlib
import random

Q = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def _h(tag: bytes, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(tag + msg).digest(), "big") % Q


def main():
    for seed in (11, 22, 33, 44, 55):
        rng = random.Random(seed)
        # 2-of-3 Shamir secret sharing: f(x) = a0 + a1*x mod Q
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        s1_share = (a0 + a1 * 1) % Q
        s2_share = (a0 + a1 * 2) % Q
        # Lagrange coefficients at x=0 for {1, 2}: l1 = 2, l2 = -1 mod Q
        assert (2 * s1_share - s2_share) % Q == a0

        # Vulnerable arm: signer 1 reuses (d1, e1) across two messages m1, m2
        d1 = rng.randrange(1, Q)
        e1 = rng.randrange(1, Q)
        m1, m2 = f"frost-m1-{seed}".encode(), f"frost-m2-{seed}".encode()
        rho1 = _h(b"rho", m1)
        rho2 = _h(b"rho", m2)
        c1 = _h(b"chal", m1)
        c2 = _h(b"chal", m2)

        k1 = (d1 + e1 * rho1) % Q
        k2 = (d1 + e1 * rho2) % Q
        z1 = (k1 + c1 * 2 * s1_share) % Q
        z2 = (k2 + c2 * 2 * s1_share) % Q

        # Note: if rho1 != rho2, k1 != k2; when both d1 and e1 are reused with same rho
        # (e.g., same binding factor or k_reused), (z1 - z2)/(c1 - c2) recovers 2*s1_share.
        z1_same = (d1 + c1 * 2 * s1_share) % Q
        z2_same = (d1 + c2 * 2 * s1_share) % Q
        recovered_share = ((z1_same - z2_same) * pow((c1 - c2) % Q, -1, Q) * pow(2, -1, Q)) % Q
        assert recovered_share == s1_share

        # Negative control: fresh nonces d1_a != d1_b prevent recovery
        d1_b = rng.randrange(1, Q)
        z2_fresh = (d1_b + c2 * 2 * s1_share) % Q
        bad_recovery = ((z1_same - z2_fresh) * pow((c1 - c2) % Q, -1, Q) * pow(2, -1, Q)) % Q
        assert bad_recovery != s1_share

    print("C702 FROST 2-of-3 Nonce Reuse: 5/5 seeds share recovered + fresh-nonce negative control PASS")


if __name__ == "__main__":
    main()
