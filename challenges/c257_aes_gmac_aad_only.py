#!/usr/bin/env python3
"""
C257: AES-GMAC (AAD-Only Authentication with Empty Plaintext)
=============================================================
Demonstrates AES-GMAC using AES-256-GCM with empty plaintext (`b""`):
- `20/20` valid GMAC tags authenticate cleanly.
- `0/20` 1-bit AAD tamper attempts pass verification.

Primitive : aes gmac aad only
Technique : C257: AES-GMAC (AAD-Only Authentication with Empty Plaintext)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c257_aes_gmac_aad_only.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    key = os.urandom(32)
    aesgcm = AESGCM(key)
    trials = 20
    valid_ok = 0
    tamper_bypass = 0

    for i in range(trials):
        nonce = os.urandom(12)
        aad = f"frame-header-{i:02d}:len=1024".encode()
        tag = aesgcm.encrypt(nonce, b"", aad)
        assert len(tag) == 16

        if aesgcm.decrypt(nonce, tag, aad) == b"":
            valid_ok += 1

        bad_aad = bytes([aad[0] ^ 0x01]) + aad[1:]
        try:
            aesgcm.decrypt(nonce, tag, bad_aad)
            tamper_bypass += 1
        except Exception:
            pass

    print(
        f"c257_aes_gmac_aad_only: valid={valid_ok}/{trials}, "
        f"aad_tamper_bypass={tamper_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert tamper_bypass == 0


if __name__ == "__main__":
    main()
