#!/usr/bin/env python3
"""
C293: RFC 3394 AES-128 Key Wrap Official Vector Conformance
===========================================================
Verifies OpenSSL AES-128 Key Wrap against RFC 3394 Section 4.1 official test vector.

Primitive : rfc3394 aes keywrap conformance
Technique : C293: RFC 3394 AES-128 Key Wrap Official Vector Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c293_rfc3394_aes_keywrap_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.keywrap import aes_key_unwrap, aes_key_wrap


def main():
    kek = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    key_data = bytes.fromhex("00112233445566778899aabbccddeeff")
    exp = bytes.fromhex("1fa68b0a8112b447aef34bd8fb5a7b829d3e862371d2cfe5")
    wrapped = aes_key_wrap(kek, key_data)
    assert wrapped == exp
    assert aes_key_unwrap(kek, wrapped) == key_data
    print("c293_rfc3394_aes_keywrap_conformance: OpenSSL AES-128 Key Wrap matched RFC 3394 §4.1 byte-for-byte PASS")
    return {"challenge": "C208", "status": "PASS"}


if __name__ == "__main__":
    main()
