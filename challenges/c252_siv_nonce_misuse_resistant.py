#!/usr/bin/env python3
"""
C252: Nonce-Misuse-Resistant Synthetic-IV (SIV) AEAD Concept Demo.
Demonstrates how SIV (IV = HMAC-SHA256(K_mac, nonce || pt)[:16]) prevents
keystream reuse on distinct plaintexts even when the caller reuses a nonce
(0/20 keystream leaks), contrasted with raw AES-CTR nonce reuse (20/20 leaked).

Primitive : siv nonce misuse resistant
Technique : C252: Nonce-Misuse-Resistant Synthetic-IV (SIV) AEAD Concept Demo.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c252_siv_nonce_misuse_resistant.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import hashlib
import hmac
import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def siv_encrypt(k_enc: bytes, k_mac: bytes, nonce: bytes, pt: bytes) -> tuple[bytes, bytes]:
    siv = hmac.new(k_mac, nonce + pt, hashlib.sha256).digest()[:16]
    enc = Cipher(algorithms.AES(k_enc), modes.CTR(siv)).encryptor()
    return siv, enc.update(pt) + enc.finalize()


def main():
    t0 = time.perf_counter()
    k_enc, k_mac = os.urandom(16), os.urandom(16)
    trials = 20
    ctr_leaks, siv_ctrl = 0, 0

    for _ in range(trials):
        reused_nonce = os.urandom(16)
        pt1, pt2 = os.urandom(32), os.urandom(32)

        # Raw AES-CTR with reused nonce leaks pt2 = ct1 ^ ct2 ^ pt1
        c1 = Cipher(algorithms.AES(k_enc), modes.CTR(reused_nonce)).encryptor().update(pt1)
        c2 = Cipher(algorithms.AES(k_enc), modes.CTR(reused_nonce)).encryptor().update(pt2)
        if bytes(a ^ b ^ c for a, b, c in zip(c1, c2, pt1)) == pt2:
            ctr_leaks += 1

        # Negative control: SIV derives distinct synthetic IVs even under reused nonce
        siv1, sc1 = siv_encrypt(k_enc, k_mac, reused_nonce, pt1)
        siv2, sc2 = siv_encrypt(k_enc, k_mac, reused_nonce, pt2)
        if siv1 == siv2 or bytes(a ^ b ^ c for a, b, c in zip(sc1, sc2, pt1)) == pt2:
            siv_ctrl += 1

    assert ctr_leaks == trials
    assert siv_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C252 Nonce-Misuse-Resistant SIV vs CTR: ctr_leaks={ctr_leaks}/{trials}, siv_ctrl={siv_ctrl}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
