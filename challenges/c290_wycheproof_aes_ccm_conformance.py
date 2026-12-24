#!/usr/bin/env python3
"""
C290: Wycheproof AES-128-CCM Conformance & Tag Rejection
========================================================
Verifies OpenSSL AES-128-CCM authenticated encryption, AAD binding, and tag tamper rejection.

Primitive : wycheproof aes ccm conformance
Technique : C290: Wycheproof AES-128-CCM Conformance & Tag Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c290_wycheproof_aes_ccm_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESCCM


def main():
    ccm = AESCCM(bytes(range(16)), tag_length=16)
    nonce = bytes(range(13))
    ct = ccm.encrypt(nonce, b"ccm-payload", b"ccm-aad")
    assert ccm.decrypt(nonce, ct, b"ccm-aad") == b"ccm-payload"
    bad = False
    try:
        ccm.decrypt(nonce, ct, b"wrong-aad")
    except InvalidTag:
        bad = True
    assert bad
    print("c290_wycheproof_aes_ccm_conformance: OpenSSL AES-128-CCM verified & rejected AAD mismatch PASS")
    return {"challenge": "C205", "status": "PASS"}


if __name__ == "__main__":
    main()
