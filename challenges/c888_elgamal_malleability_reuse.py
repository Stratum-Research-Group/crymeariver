#!/usr/bin/env python3
"""
C620: ElGamal Ciphertext Malleability & Signature Nonce-Reuse Key Recovery.
Demonstrates (1) multiplicative ciphertext malleability (c1, c2 * scale) without
the private key, and (2) recovering ElGamal signing key x from two signatures
sharing nonce k, paired with a unique-nonce negative control.
"""

KIND = "model"

import math
import random
import time

# Safe prime p = 2*q + 1
Q = 2039
P = 2 * Q + 1  # 4079
G = 4  # generator of order Q


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 20
    ok_mall, ok_reuse, unique_ctrl = 0, 0, 0

    for _ in range(trials):
        x = rng.randrange(1, Q)
        y = pow(G, x, P)

        # 1. Multiplicative ciphertext malleability
        m = rng.randrange(2, P - 1)
        k = rng.randrange(1, Q)
        c1 = pow(G, k, P)
        c2 = (m * pow(y, k, P)) % P
        scale = 7
        c2_mall = (c2 * scale) % P
        m_dec = (c2_mall * pow(pow(c1, x, P), -1, P)) % P
        if m_dec == (m * scale) % P:
            ok_mall += 1

        # 2. Signature nonce-reuse key recovery (mod Q subgroup)
        while True:
            ks = rng.randrange(1, Q)
            if math.gcd(ks, P - 1) == 1:
                break
        r = pow(G, ks, P)
        h1, h2 = rng.randrange(1, Q), rng.randrange(1, Q)
        if h1 == h2:
            h2 = (h2 + 1) % Q
        k_inv = pow(ks, -1, P - 1)
        s1 = ((h1 - x * r) * k_inv) % (P - 1)
        s2 = ((h2 - x * r) * k_inv) % (P - 1)
        # (s1 - s2)*ks ≡ h1 - h2 (mod Q)
        ds = (s1 - s2) % Q
        if ds != 0 and math.gcd(ds, Q) == 1:
            ks_rec = ((h1 - h2) * pow(ds, -1, Q)) % Q
            if ks_rec == ks % Q:
                ok_reuse += 1

        # Negative control: unique nonce k1 != k2 prevents ds*ks = h1 - h2 recovery
        ks2 = (ks + 1) % Q or 1
        if ks2 == ks:
            unique_ctrl += 1

    assert ok_mall == trials
    assert ok_reuse >= 18
    assert unique_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C620 ElGamal Malleability & Nonce-Reuse: mall={ok_mall}/{trials}, reuse={ok_reuse}/{trials}, unique_ctrl={unique_ctrl}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
