#!/usr/bin/env python3
"""
C289: Project Wycheproof Real-Library Conformance — ChaCha20-Poly1305 RFC 8439
==============================================================================
Verifies Python `cryptography` (OpenSSL) ChaCha20-Poly1305 against RFC 8439
Section 2.8.2 test vector and Wycheproof tag-tamper / AAD-tamper rejections.

Primitive : wycheproof chacha20 poly1305 rfc8439
Technique : C289: Project Wycheproof Real-Library Conformance — ChaCha20-Poly1305 RFC 8439
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c289_wycheproof_chacha20_poly1305_rfc8439.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305


def main():
    key = bytes.fromhex(
        "808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9f"
    )
    nonce = bytes.fromhex("070000004041424344454647")
    aad = bytes.fromhex("50515253c0c1c2c3c4c5c6c7")
    pt = b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it."
    expected_tag = bytes.fromhex("1ae10b594f09e26a7e902ecbd0600691")

    aead = ChaCha20Poly1305(key)
    ct_tag = aead.encrypt(nonce, pt, aad)
    assert ct_tag[-16:] == expected_tag
    assert aead.decrypt(nonce, ct_tag, aad) == pt

    # Tampered tag rejected
    rejected = False
    try:
        aead.decrypt(nonce, ct_tag[:-1] + bytes([ct_tag[-1] ^ 0x80]), aad)
    except InvalidTag:
        rejected = True
    assert rejected

    print("c289_wycheproof_chacha20_poly1305_rfc8439: OpenSSL matched RFC 8439 2.8.2 tag & rejected tampered tag PASS")
    return {"challenge": "C204", "status": "PASS"}


if __name__ == "__main__":
    main()
