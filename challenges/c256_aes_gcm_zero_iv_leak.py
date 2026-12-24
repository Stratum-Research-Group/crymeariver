#!/usr/bin/env python3
"""
C256: AES-GCM Fixed/Zero-IV Deterministic Ciphertext Equality Leak
==================================================================
Demonstrates why reusing a fixed or all-zero 96-bit IV with AES-GCM leaks
plaintext equality (violating IND-CPA):
- Encrypting the same plaintext 20 times with `iv = b"\x00" * 12` yields only
  `1/20` unique ciphertexts.
- Control: Fresh random 96-bit nonces (`os.urandom(12)`) yield `20/20` unique
  ciphertexts for the same plaintext.

Primitive : aes gcm zero iv leak
Technique : C256: AES-GCM Fixed/Zero-IV Deterministic Ciphertext Equality Leak
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c256_aes_gcm_zero_iv_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    key = os.urandom(32)
    aesgcm = AESGCM(key)
    pt = b"status=APPROVED&amount=5000"
    aad = b"v1"
    trials = 20

    zero_iv = b"\x00" * 12
    fixed_cts = {aesgcm.encrypt(zero_iv, pt, aad) for _ in range(trials)}
    rand_cts = {aesgcm.encrypt(os.urandom(12), pt, aad) for _ in range(trials)}
    fresh_ctrl_collisions = trials - len(rand_cts)

    print(
        f"c256_aes_gcm_zero_iv_leak: zero_iv_unique={len(fixed_cts)}/{trials}, "
        f"random_iv_unique={len(rand_cts)}/{trials}"
    )
    assert len(fixed_cts) == 1
    assert fresh_ctrl_collisions == 0


if __name__ == "__main__":
    main()
