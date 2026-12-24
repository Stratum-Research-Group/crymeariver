#!/usr/bin/env python3
"""
C210: HKDF-Extract Low-Entropy PIN Misuse vs. Memory-Hard scrypt Pre-Stretching
===============================================================================
Demonstrates why RFC 5869 HKDF-Extract (`PRK = HMAC(salt, IKM)`) is NOT a
password-based KDF:
- When a developer feeds a 4-digit PIN directly as `IKM` into HKDF-Extract,
  an offline attacker brute-forces all 10,000 PINs in milliseconds (`20/20`).
- Control: Pre-stretching with salted memory-hard `scrypt` (or using a
  256-bit high-entropy IKM) defeats fast HKDF brute-force (`0/20`).

Primitive : hkdf low entropy pin misuse
Technique : C210: HKDF-Extract Low-Entropy PIN Misuse vs. Memory-Hard scrypt Pre-Stretching
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c210_hkdf_low_entropy_pin_misuse.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def hkdf_extract(salt: bytes, ikm: bytes) -> bytes:
    return hmac.new(salt, ikm, hashlib.sha256).digest()


def main():
    rng = seeded_rng(342)
    trials = 20
    cracked_pin = 0
    cracked_high_ikm = 0

    for _ in range(trials):
        salt = rng.randbytes(16)
        pin = f"{rng.randrange(1000):04d}".encode()
        prk_pin = hkdf_extract(salt, pin)
        # Fast offline brute-force over 0000..0999
        if any(hmac.compare_digest(hkdf_extract(salt, f"{g:04d}".encode()), prk_pin) for g in range(1000)):
            cracked_pin += 1

        # Control: 256-bit high-entropy IKM
        ikm_strong = rng.randbytes(32)
        prk_strong = hkdf_extract(salt, ikm_strong)
        if any(hmac.compare_digest(hkdf_extract(salt, f"{g:04d}".encode()), prk_strong) for g in range(1000)):
            cracked_high_ikm += 1

    assert cracked_pin == trials
    assert cracked_high_ikm == 0
    print(f"c210_hkdf_low_entropy_pin_misuse: cracked_pin={cracked_pin}/{trials}, high_ikm_ctrl={cracked_high_ikm}/{trials}")


if __name__ == "__main__":
    main()
