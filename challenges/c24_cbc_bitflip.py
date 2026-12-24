#!/usr/bin/env python3
"""
C24: AES-CBC Bit-Flipping / Malleability Attack.
Demonstrates forging 'role=admn' from 'role=user' by flipping IV bytes in
unauthenticated AES-CBC, paired with an AES-GCM authenticated negative control.

Primitive : cbc bitflip
Technique : C24: AES-CBC Bit-Flipping / Malleability Attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c24_cbc_bitflip.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    t0 = time.perf_counter()
    key = os.urandom(16)
    trials = 20
    ok, gcm_ctrl = 0, 0
    pt = b"role=user;uid=01"  # 16 bytes
    target = b"role=admn;uid=01"
    delta = bytes(a ^ b for a, b in zip(pt, target))

    for _ in range(trials):
        iv = os.urandom(16)
        enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
        ct = enc.update(pt) + enc.finalize()
        iv_forged = bytes(a ^ b for a, b in zip(iv, delta))
        dec = Cipher(algorithms.AES(key), modes.CBC(iv_forged)).decryptor()
        rec = dec.update(ct) + dec.finalize()
        if rec == target:
            ok += 1

        # Negative control: AES-GCM rejects bit-flipped ciphertext
        nonce = os.urandom(12)
        aesgcm = AESGCM(key)
        ct_gcm = aesgcm.encrypt(nonce, pt, b"")
        tampered_gcm = ct_gcm[:5] + bytes([ct_gcm[5] ^ 1]) + ct_gcm[6:]
        try:
            aesgcm.decrypt(nonce, tampered_gcm, b"")
            gcm_ctrl += 1
        except Exception:
            pass

    assert ok == trials
    assert gcm_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C24 AES-CBC Bit-Flipping: {ok}/{trials} forged, aesgcm_ctrl={gcm_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
