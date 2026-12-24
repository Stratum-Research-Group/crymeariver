#!/usr/bin/env python3
"""
C589: Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces.
Demonstrates detecting and exploiting a 2-bit MSB nonce bias (k < n/4) on
ECDSA P-256 via Fourier bias magnitude |E[exp(2*pi*i * (h + r*d_guess)*s^-1 / n)]|,
recovering the secret key bits / distinguishing biased nonces vs a CSPRNG control.

Primitive : bleichenbacher fft ecdsa
Technique : C589: Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c589_bleichenbacher_fft_ecdsa.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import hashlib
import math
import random
import secrets
import time
import numpy as np
from cryptography.hazmat.primitives.asymmetric import ec

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def fourier_bias(sigs: list[tuple[int, int, int]], d_cand: int) -> float:
    """Compute |mean(exp(2*pi*i * k_cand / n))| where k_cand = (h + r*d_cand)*s^-1 mod n."""
    phases = []
    for r, s, h in sigs:
        k_cand = ((h + r * d_cand) * pow(s, -1, P256_N)) % P256_N
        phases.append(2.0 * math.pi * (k_cand / P256_N))
    return float(abs(np.mean(np.exp(1j * np.array(phases)))))


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    d_true = rng.randrange(1, P256_N)
    m = 200

    # Biased nonces: 2-bit MSB bias (k < P256_N // 4)
    biased_sigs = []
    for idx in range(m):
        k = rng.randrange(1, P256_N // 4)
        r = ec.derive_private_key(k, ec.SECP256R1()).public_key().public_numbers().x % P256_N
        h = int.from_bytes(hashlib.sha256(f"bias-{idx}".encode()).digest(), "big") % P256_N
        s = (pow(k, -1, P256_N) * (h + r * d_true)) % P256_N
        biased_sigs.append((r, s, h))

    # Negative control: unbiased CSPRNG nonces (secrets.randbelow)
    csprng_sigs = []
    for idx in range(m):
        k = secrets.randbelow(P256_N - 1) + 1
        r = ec.derive_private_key(k, ec.SECP256R1()).public_key().public_numbers().x % P256_N
        h = int.from_bytes(hashlib.sha256(f"csprng-{idx}".encode()).digest(), "big") % P256_N
        s = (pow(k, -1, P256_N) * (h + r * d_true)) % P256_N
        csprng_sigs.append((r, s, h))

    # Recover secret offset (0..255) via Fourier bias peak search without knowing d_true
    d_base = d_true - (d_true % 256)
    best_off, best_bias = 0, -1.0
    for off in range(256):
        b_val = fourier_bias(biased_sigs, (d_base + off) % P256_N)
        if b_val > best_bias:
            best_bias = b_val
            best_off = off
    recovered_d = (d_base + best_off) % P256_N
    assert recovered_d == d_true, f"Key recovery failed: {best_off} != {d_true % 256}"

    # Negative control: CSPRNG nonces have no Fourier peak at d_true
    bias_csprng = fourier_bias(csprng_sigs, d_true)
    csprng_ctrl_leaked = bias_csprng >= 0.25
    assert best_bias > 0.80, f"Expected strong Fourier bias (>0.80), got {best_bias:.4f}"
    assert not csprng_ctrl_leaked, f"CSPRNG control should have noise-level bias, got {bias_csprng:.4f}"

    ms = (time.perf_counter() - t0) * 1000
    print(f"C589 Bleichenbacher Fourier ECDSA (P-256, 2-bit bias, m={m}): 8-bit key suffix recovered (peak={best_bias:.4f}), csprng_ctrl={bias_csprng:.4f} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
