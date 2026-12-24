#!/usr/bin/env python3
"""
C184: RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance
===========================================================
Verifies OpenSSL PBKDF2-HMAC-SHA1 against RFC 6070 Section 2 test vector (c=4096).

Primitive : rfc6070 pbkdf2 hmac sha1 conformance
Technique : C184: RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c184_rfc6070_pbkdf2_hmac_sha1_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def main():
    out = hashlib.pbkdf2_hmac("sha1", b"password", b"salt", 4096, dklen=20)
    assert out == bytes.fromhex("4b007901b765489abead49d926f721d065a429c1")
    assert hashlib.pbkdf2_hmac("sha1", b"wrong", b"salt", 4096, dklen=20) != out
    print("c184_rfc6070_pbkdf2_hmac_sha1_conformance: hashlib PBKDF2-HMAC-SHA1 matched RFC 6070 §2 byte-for-byte PASS")
    return {"challenge": "C115", "status": "PASS"}


if __name__ == "__main__":
    main()
