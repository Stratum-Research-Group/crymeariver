#!/usr/bin/env python3
"""
C288: Project Wycheproof Real-Library Conformance — AES-GCM Edge Cases
======================================================================
Exercises Python `cryptography` (OpenSSL) AES-256-GCM against canonical
Wycheproof edge cases: empty plaintext (AAD-only authentication), 1-bit tag
flip rejection, AAD mismatch rejection, and invalid 0-byte nonce rejection.

Primitive : wycheproof aes gcm edge cases
Technique : C288: Project Wycheproof Real-Library Conformance — AES-GCM Edge Cases
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c288_wycheproof_aes_gcm_edge_cases.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    key = bytes(range(32))
    nonce = bytes(range(12))
    gcm = AESGCM(key)

    # 1. Empty plaintext with AAD authenticates cleanly
    ct_empty = gcm.encrypt(nonce, b"", b"header-aad")
    assert gcm.decrypt(nonce, ct_empty, b"header-aad") == b""

    # 2. 1-bit tag flip rejected
    bad_tag = ct_empty[:-1] + bytes([ct_empty[-1] ^ 1])
    rejected_tag = False
    try:
        gcm.decrypt(nonce, bad_tag, b"header-aad")
    except InvalidTag:
        rejected_tag = True
    assert rejected_tag

    # 3. AAD mismatch rejected
    rejected_aad = False
    try:
        gcm.decrypt(nonce, ct_empty, b"wrong-aad")
    except InvalidTag:
        rejected_aad = True
    assert rejected_aad

    # 4. 0-byte nonce rejected
    rejected_iv = False
    try:
        gcm.encrypt(b"", b"msg", b"")
    except ValueError:
        rejected_iv = True
    assert rejected_iv

    print("c288_wycheproof_aes_gcm_edge_cases: OpenSSL AES-256-GCM passed empty-PT, tag-flip, AAD-mismatch & 0-IV checks PASS")
    return {"challenge": "C203", "status": "PASS"}


if __name__ == "__main__":
    main()
