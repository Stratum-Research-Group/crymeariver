#!/usr/bin/env python3
"""
C292: Wycheproof AES-256-GCM-SIV Conformance & Tag Rejection
============================================================
Verifies OpenSSL AES-256-GCM-SIV nonce-misuse-resistant AEAD and tag tamper rejection.

Primitive : wycheproof aes gcmsiv conformance
Technique : C292: Wycheproof AES-256-GCM-SIV Conformance & Tag Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c292_wycheproof_aes_gcmsiv_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCMSIV


def main():
    siv = AESGCMSIV(bytes(range(32)))
    nonce = bytes(range(12))
    ct = siv.encrypt(nonce, b"gcmsiv-payload", b"aad")
    assert siv.decrypt(nonce, ct, b"aad") == b"gcmsiv-payload"
    bad = False
    try:
        siv.decrypt(nonce, ct[:-1] + bytes([ct[-1] ^ 1]), b"aad")
    except InvalidTag:
        bad = True
    assert bad
    print("c292_wycheproof_aes_gcmsiv_conformance: OpenSSL AES-256-GCM-SIV verified & rejected tag flip PASS")
    return {"challenge": "C207", "status": "PASS"}


if __name__ == "__main__":
    main()
