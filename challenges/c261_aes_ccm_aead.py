#!/usr/bin/env python3
"""
C261: RFC 3610 AES-256-CCM Authenticated Encryption
===================================================
Verifies AES-256-CCM (`AESCCM` with 13-byte nonce and 16-byte tag):
- `20/20` valid encrypt/decrypt round-trips succeed.
- `0/20` 1-bit AAD tamper attempts pass verification.
- `0/20` 1-bit ciphertext tamper attempts pass verification.

Primitive : aes ccm aead
Technique : C261: RFC 3610 AES-256-CCM Authenticated Encryption
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c261_aes_ccm_aead.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESCCM


def main():
    key = os.urandom(32)
    ccm = AESCCM(key, tag_length=16)
    trials = 20
    valid_ok = 0
    aad_bypass = 0
    ct_bypass = 0

    for i in range(trials):
        nonce = os.urandom(13)
        aad = f"ccm-hdr-{i:02d}".encode()
        pt = f"ccm-body-{i:02d}".encode()
        ct = ccm.encrypt(nonce, pt, aad)

        if ccm.decrypt(nonce, ct, aad) == pt:
            valid_ok += 1

        bad_aad = bytes([aad[0] ^ 0x01]) + aad[1:]
        try:
            ccm.decrypt(nonce, ct, bad_aad)
            aad_bypass += 1
        except Exception:
            pass

        bad_ct = bytes([ct[0] ^ 0x01]) + ct[1:]
        try:
            ccm.decrypt(nonce, bad_ct, aad)
            ct_bypass += 1
        except Exception:
            pass

    print(
        f"c261_aes_ccm_aead: valid={valid_ok}/{trials}, "
        f"aad_bypass={aad_bypass}/{trials}, ct_bypass={ct_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert aad_bypass == 0
    assert ct_bypass == 0


if __name__ == "__main__":
    main()
