#!/usr/bin/env python3
"""
C832 [MODEL]: ML-DSA (FIPS 204) Hedged-Randomness Domain-Separation Guard.
Verifies distinct signing randomness rho'' across hedged vs deterministic modes.
"""

import hashlib

KIND = "model"


def derive_mldsa_rho_prime(k_seed: bytes, rnd: bytes, mu: bytes) -> bytes:
    if len(rnd) != 32:
        raise ValueError("FIPS 204 rnd must be 32 bytes")
    return hashlib.shake_256(k_seed + rnd + mu).digest(64)


def main() -> None:
    k = b"\x11" * 32
    mu = b"\x22" * 64
    r_det = derive_mldsa_rho_prime(k, bytes(32), mu)
    r_hedged = derive_mldsa_rho_prime(k, b"\x99" * 32, mu)
    assert r_det != r_hedged
    assert len(r_det) == 64
    print("C832 ML-DSA Hedged-Randomness Domain Guard: verified PASS")


if __name__ == "__main__":
    main()
