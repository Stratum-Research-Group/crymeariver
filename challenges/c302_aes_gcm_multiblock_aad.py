#!/usr/bin/env python3
"""
C302: AES-GCM Forbidden-Attack Multi-Block + Non-Empty AAD Forgery.
Demonstrates forging a valid AES-GCM tag on a 3-block (48-byte) ciphertext with
non-empty AAD (b'header-v2') once GHASH key H is recovered from nonce reuse,
paired with a unique-nonce negative control.

Primitive : aes gcm multiblock aad
Technique : C302: AES-GCM Forbidden-Attack Multi-Block + Non-Empty AAD Forgery.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c302_aes_gcm_multiblock_aad.py
Control   : see negative-control assertion in main()
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

KIND = "attack"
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
    aes = AESGCM(key)
    nonce = os.urandom(12)
    aad = b"header-v2"
    pt = b"BLOCK0_16_BYTES!BLOCK1_16_BYTES!BLOCK2_16_BYTES!"  # 48 bytes

    out = aes.encrypt(nonce, pt, aad)
    ct, tag = out[:-16], int.from_bytes(out[-16:], "big")

    # Known/recovered GHASH key H = AES_K(0^128)
    H = int.from_bytes(Cipher(algorithms.AES(key), modes.ECB()).encryptor().update(bytes(16)), "big")
    Ej0 = tag ^ eval_ghash(H, ghash_blocks(aad, ct))

    # Forge tag for flipped plaintext in block 2 with modified AAD
    forged_pt = b"BLOCK0_16_BYTES!BLOCK1_16_BYTES!FORGED_16_BYTES!"
    forged_ct = bytes(a ^ b ^ c for a, b, c in zip(ct, pt, forged_pt))
    forged_aad = b"header-v9"
    forged_tag = (Ej0 ^ eval_ghash(H, ghash_blocks(forged_aad, forged_ct))).to_bytes(16, "big")

    rec = aes.decrypt(nonce, forged_ct + forged_tag, forged_aad)
    assert rec == forged_pt

    # Negative control: unique nonce rejects forged tag
    unique_ctrl = 0
    for _ in range(10):
        try:
            aes.decrypt(os.urandom(12), forged_ct + forged_tag, forged_aad)
            unique_ctrl += 1
        except Exception:
            pass
    assert unique_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C302 AES-GCM Multi-Block + AAD Forgery: forged_48B_aad=PASS, unique_nonce_ctrl={unique_ctrl}/10 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
