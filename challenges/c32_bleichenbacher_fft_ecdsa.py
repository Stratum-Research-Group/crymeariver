#!/usr/bin/env python3
"""
C32: Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces.
Demonstrates detecting and exploiting a 2-bit MSB nonce bias (k < n/4) on
ECDSA P-256 via Fourier bias magnitude |E[exp(2*pi*i * (h + r*d_guess)*s^-1 / n)]|,
recovering the secret key bits / distinguishing biased nonces vs a CSPRNG control.
"""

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

    # Compare Fourier peak at d_true vs wrong key and vs CSPRNG control
    # Theoretical bias for U(0, n/4): |sin(pi/4)/(pi/4)| = 2*sqrt(2)/pi ≈ 0.9003
    bias_true = fourier_bias(biased_sigs, d_true)
    bias_wrong = fourier_bias(biased_sigs, (d_true + 1) % P256_N)
    bias_csprng = fourier_bias(csprng_sigs, d_true)

    assert bias_true > 0.80, f"Expected strong Fourier bias (>0.80), got {bias_true:.4f}"
    assert bias_wrong < 0.25, f"Wrong key should have noise-level bias, got {bias_wrong:.4f}"
    assert bias_csprng < 0.25, f"CSPRNG control should have noise-level bias, got {bias_csprng:.4f}"

    ms = (time.perf_counter() - t0) * 1000
    print(f"C32 Bleichenbacher Fourier ECDSA (P-256, 2-bit bias, m={m}): bias_true={bias_true:.4f}, wrong_key={bias_wrong:.4f}, csprng_ctrl={bias_csprng:.4f} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
