#!/usr/bin/env python3
"""
C263: RFC 7253 AES-256-OCB3 Authenticated Encryption
====================================================
Verifies AES-256-OCB3 (`AESOCB3` with 12-byte nonce):
- `20/20` valid encrypt/decrypt round-trips succeed.
- `0/20` 1-bit AAD tamper attempts pass verification.
- `0/20` 1-bit ciphertext tamper attempts pass verification.

Primitive : aes ocb3 aead
Technique : C263: RFC 7253 AES-256-OCB3 Authenticated Encryption
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c263_aes_ocb3_aead.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESOCB3


def main():
    key = os.urandom(32)
    ocb = AESOCB3(key)
    trials = 20
    valid_ok = 0
    aad_bypass = 0
    ct_bypass = 0

    for i in range(trials):
        nonce = os.urandom(12)
        aad = f"ocb3-hdr-{i:02d}".encode()
        pt = f"ocb3-body-{i:02d}".encode()
        ct = ocb.encrypt(nonce, pt, aad)

        if ocb.decrypt(nonce, ct, aad) == pt:
            valid_ok += 1

        bad_aad = bytes([aad[0] ^ 0x01]) + aad[1:]
        try:
            ocb.decrypt(nonce, ct, bad_aad)
            aad_bypass += 1
        except Exception:
            pass

        bad_ct = bytes([ct[0] ^ 0x01]) + ct[1:]
        try:
            ocb.decrypt(nonce, bad_ct, aad)
            ct_bypass += 1
        except Exception:
            pass

    print(
        f"c263_aes_ocb3_aead: valid={valid_ok}/{trials}, "
        f"aad_bypass={aad_bypass}/{trials}, ct_bypass={ct_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert aad_bypass == 0
    assert ct_bypass == 0
    return {"valid_ok": valid_ok, "aad_bypass": aad_bypass, "ct_bypass": ct_bypass}


if __name__ == "__main__":
    main()
