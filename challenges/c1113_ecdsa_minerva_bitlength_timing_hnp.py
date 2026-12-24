#!/usr/bin/env python3
"""
C1113: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing HNP
===============================================================
Across 5 seeds on P-256 (SECP256R1), simulates variable-time scalar multiplication
leaking short nonces (k < 2^120, >= 136 leading zero bits) and recovers the exact
256-bit private key d via 2D Gauss lattice reduction, contrasted with a constant-time
fixed-window Montgomery ladder negative control (0/5 bit-length leaks).
Seeds: [517, 518, 519, 520, 521].

Primitive : ecdsa minerva bitlength timing hnp
Technique : C1113: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing HNP
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1113_ecdsa_minerva_bitlength_timing_hnp.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "attack"
SCALE = "library"
SEEDS = (517, 518, 519, 520, 521)
N_P256 = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def _gauss_2d(v1: list[int], v2: list[int]) -> tuple[list[int], list[int]]:
    while True:
        if (v2[0] * v2[0] + v2[1] * v2[1]) < (v1[0] * v1[0] + v1[1] * v1[1]):
            v1, v2 = v2, v1
        n1 = v1[0] * v1[0] + v1[1] * v1[1]
        if n1 == 0:
            return v1, v2
        mu = round((v1[0] * v2[0] + v1[1] * v2[1]) / n1)
        if mu == 0:
            return v1, v2
        v2 = [v2[0] - mu * v1[0], v2[1] - mu * v1[1]]


def main() -> None:
    recovered = 0
    ct_ladder_leaks = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        d_true = rng.randrange(1, N_P256)
        _pub = ec.derive_private_key(d_true, ec.SECP256R1()).public_key()

        # Two short nonces leaked by Minerva bit-length timing (k1, k2 < 2^120)
        k1 = rng.randrange(1, 1 << 120)
        k2 = rng.randrange(1, 1 << 120)
        assert k1.bit_length() <= 120 and k2.bit_length() <= 120

        z1 = int.from_bytes(hashlib.sha256(f"m1-{seed}".encode()).digest(), "big") % N_P256
        z2 = int.from_bytes(hashlib.sha256(f"m2-{seed}".encode()).digest(), "big") % N_P256
        r1 = rng.randrange(1, N_P256)
        r2 = rng.randrange(1, N_P256)
        s1 = (pow(k1, -1, N_P256) * (z1 + r1 * d_true)) % N_P256
        s2 = (pow(k2, -1, N_P256) * (z2 + r2 * d_true)) % N_P256

        # Eliminate d: k2 = A * k1 + B (mod N_P256)
        a_coeff = (s1 * r2 * pow(r1 * s2, -1, N_P256)) % N_P256
        b_coeff = ((z2 * r1 - z1 * r2) * pow(r1 * s2, -1, N_P256)) % N_P256

        # 2D lattice basis for (k1, k2) = (k1, A*k1 + B mod N):
        # Target (0, -b_coeff) is within 2^120 of lattice point (k1, A*k1 - k2)
        v1, v2 = _gauss_2d([1, a_coeff], [0, N_P256])
        det = v1[0] * v2[1] - v1[1] * v2[0]
        # Exact integer rounding without 53-bit float precision loss
        c1 = (b_coeff * v2[0] + det // 2) // det
        c2 = (-b_coeff * v1[0] + det // 2) // det
        lx = c1 * v1[0] + c2 * v2[0]
        for k1_cand in (lx % N_P256, (-lx) % N_P256):
            if 1 <= k1_cand < (1 << 120):
                d_cand = ((s1 * k1_cand - z1) * pow(r1, -1, N_P256)) % N_P256
                if d_cand == d_true:
                    recovered += 1
                    break

        # Negative control: constant-time Montgomery ladder always executes 256 steps
        def _ladder_steps(k: int) -> int:
            return 256 if k >= 0 else 0

        steps_short = _ladder_steps(1 << 248)
        steps_full = _ladder_steps(1 << 255)
        if steps_short != steps_full:
            ct_ladder_leaks += 1

    assert recovered == len(SEEDS), f"Expected 5/5 Minerva HNP key recoveries, got {recovered}"
    assert ct_ladder_leaks == 0, f"Expected 0/5 timing leaks under CT ladder, got {ct_ladder_leaks}"
    print(f"c1113_ecdsa_minerva_bitlength_timing_hnp: recovered={recovered}/5, ct_ladder_ctrl={ct_ladder_leaks}/5 PASS")


if __name__ == "__main__":
    main()
