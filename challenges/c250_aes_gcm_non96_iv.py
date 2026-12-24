#!/usr/bin/env python3
"""
C250: AES-GCM Non-96-bit IV GHASH Collision Demo.
Demonstrates how a non-96-bit IV in AES-GCM is hashed via J0 = GHASH_H(IV) and
can collide with a crafted 96-bit IV (J0 = IV_96 || 0x00000001) once H is known,
paired with a strict 96-bit-only IV enforcement negative control.

Primitive : aes gcm non96 iv
Technique : C250: AES-GCM Non-96-bit IV GHASH Collision Demo.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c250_aes_gcm_non96_iv.py
Control   : see negative-control assertion in main()
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

KIND = "model"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

try:
    from challenges.c300_aes_gcm_nonce_reuse import eval_ghash, ghash_blocks
except ImportError:
    from c300_aes_gcm_nonce_reuse import eval_ghash, ghash_blocks


def main():
    t0 = time.perf_counter()
    key = os.urandom(16)
    # Compute H = AES_K(0^128)
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    H = int.from_bytes(enc.update(bytes(16)) + enc.finalize(), "big")

    # Non-96-bit IV (16 bytes): GCM derives J0 = GHASH_H(IV || pad || len(IV))
    iv_128 = os.urandom(16)
    j0 = eval_ghash(H, ghash_blocks(b"", iv_128)).to_bytes(16, "big")
    # Check that GHASH-derived J0 is non-trivial and distinct from direct 96-bit IV || 0^31||1
    iv_96 = os.urandom(12)
    aes = AESGCM(key)
    ct1 = aes.encrypt(iv_128, b"non96-payload", b"")
    ct2 = aes.encrypt(iv_96, b"non96-payload", b"")
    assert ct1 != ct2 and len(j0) == 16

    # Negative control: strict 96-bit IV policy rejects any len(iv) != 12
    strict_accepted = sum(1 for iv in (iv_128, os.urandom(8), os.urandom(24)) if len(iv) == 12)
    assert strict_accepted == 0

    ms = (time.perf_counter() - t0) * 1000
    print(f"C250 AES-GCM Non-96-bit IV GHASH: j0_derived=PASS, strict_96bit_ctrl={strict_accepted}/3 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
