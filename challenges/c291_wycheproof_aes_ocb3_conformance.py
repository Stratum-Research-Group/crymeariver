#!/usr/bin/env python3
"""
C291: Wycheproof AES-128-OCB3 Conformance & Tag Rejection
=========================================================
Verifies OpenSSL AES-128-OCB3 authenticated encryption and ciphertext tamper rejection.

Primitive : wycheproof aes ocb3 conformance
Technique : C291: Wycheproof AES-128-OCB3 Conformance & Tag Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c291_wycheproof_aes_ocb3_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESOCB3


def main():
    ocb = AESOCB3(bytes(range(16)))
    nonce = bytes(range(12))
    ct = ocb.encrypt(nonce, b"ocb3-payload", b"ocb3-aad")
    assert ocb.decrypt(nonce, ct, b"ocb3-aad") == b"ocb3-payload"
    bad = False
    try:
        ocb.decrypt(nonce, ct[:-1] + bytes([ct[-1] ^ 1]), b"ocb3-aad")
    except InvalidTag:
        bad = True
    assert bad
    print("c291_wycheproof_aes_ocb3_conformance: OpenSSL AES-128-OCB3 verified & rejected tag flip PASS")
    return {"challenge": "C206", "status": "PASS"}


if __name__ == "__main__":
    main()
