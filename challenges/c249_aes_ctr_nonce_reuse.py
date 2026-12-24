#!/usr/bin/env python3
"""
C249: AES-CTR Nonce-Reuse Keystream Recovery (Many-Time Pad).
Recovers plaintext pt2 from two AES-CTR ciphertexts sharing a nonce when pt1 is
known (pt2 = ct1 ^ ct2 ^ pt1), paired with a unique-nonce negative control.

Primitive : aes ctr nonce reuse
Technique : C249: AES-CTR Nonce-Reuse Keystream Recovery (Many-Time Pad).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c249_aes_ctr_nonce_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def ctr_encrypt(key: bytes, nonce: bytes, pt: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CTR(nonce)).encryptor()
    return enc.update(pt) + enc.finalize()


def main():
    t0 = time.perf_counter()
    key = os.urandom(16)
    trials = 50
    ok, unique_ctrl = 0, 0

    for _ in range(trials):
        nonce = os.urandom(16)
        pt1 = os.urandom(32)
        pt2 = os.urandom(32)
        ct1 = ctr_encrypt(key, nonce, pt1)
        ct2 = ctr_encrypt(key, nonce, pt2)
        rec = bytes(a ^ b ^ c for a, b, c in zip(ct1, ct2, pt1))
        if rec == pt2:
            ok += 1

        # Negative control: unique nonce per message
        ct2_u = ctr_encrypt(key, os.urandom(16), pt2)
        rec_u = bytes(a ^ b ^ c for a, b, c in zip(ct1, ct2_u, pt1))
        if rec_u == pt2:
            unique_ctrl += 1

    assert ok == trials
    assert unique_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C249 AES-CTR Nonce-Reuse: {ok}/{trials} recovered, unique_nonce_ctrl={unique_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
