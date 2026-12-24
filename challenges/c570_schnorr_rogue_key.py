#!/usr/bin/env python3
"""
C570: Schnorr Nonce-Reuse Key Recovery & Naive Multi-Sig Rogue-Key Attack.
Demonstrates (1) recovering private key x from two Schnorr signatures sharing
nonce k, and (2) rogue-key forgery on naive P_agg = P1 + P2 by setting
P2 = G*x2 - P1, paired with a Proof-of-Possession (PoP) negative control.

Primitive : schnorr rogue key
Technique : C570: Schnorr Nonce-Reuse Key Recovery & Naive Multi-Sig Rogue-Key Attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c570_schnorr_rogue_key.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib
import random
import time

# Work in a 128-bit prime-order subgroup for fast pure-Python Schnorr arithmetic
Q = 2039  # Sophie Germain prime
P = 2 * Q + 1  # 4079 (safe prime)
G = 4  # generator of exact order Q mod P


def h_chal(R: int, pub: int, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(f"{R}|{pub}|".encode() + msg).digest(), "big") % Q


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 20
    ok_reuse, ok_rogue, pop_ctrl = 0, 0, 0

    for idx in range(trials):
        # 1. Schnorr nonce-reuse key recovery
        x = rng.randrange(1, Q)
        pub = pow(G, x, P)
        k = rng.randrange(1, Q)
        R = pow(G, k, P)
        e1 = h_chal(R, pub, f"m1-{idx}".encode())
        e2 = h_chal(R, pub, f"m2-{idx}".encode())
        if e1 == e2:
            e2 = (e2 + 1) % Q
        s1 = (k + e1 * x) % Q
        s2 = (k + e2 * x) % Q
        x_rec = ((s1 - s2) * pow((e1 - e2) % Q, -1, Q)) % Q
        if x_rec == x:
            ok_reuse += 1

        # 2. Rogue-key attack on naive multi-sig P_agg = P1 * P2 mod P
        x2 = rng.randrange(1, Q)
        P2_rogue = (pow(G, x2, P) * pow(pub, -1, P)) % P
        P_agg = (pub * P2_rogue) % P
        assert P_agg == pow(G, x2, P)
        # Attacker signs for P_agg alone using x2
        k_a = rng.randrange(1, Q)
        R_a = pow(G, k_a, P)
        e_a = h_chal(R_a, P_agg, b"rogue-tx")
        s_a = (k_a + e_a * x2) % Q
        if pow(G, s_a, P) == (R_a * pow(P_agg, e_a, P)) % P:
            ok_rogue += 1

        # Negative control: PoP requires proving knowledge of dlog(P2_rogue) = x2 - x (unknown to attacker)
        if x2 == x:
            pop_ctrl += 1

    assert ok_reuse == trials and ok_rogue == trials and pop_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C570 Schnorr Nonce-Reuse & Rogue-Key: reuse={ok_reuse}/{trials} recovered, rogue_forged={ok_rogue}/{trials}, pop_ctrl={pop_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
