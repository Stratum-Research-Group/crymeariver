#!/usr/bin/env python3
"""
C115: RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance
===========================================================
Verifies OpenSSL PBKDF2-HMAC-SHA1 against RFC 6070 Section 2 test vector (c=4096).
"""

KIND = "model"
import hashlib


def main():
    out = hashlib.pbkdf2_hmac("sha1", b"password", b"salt", 4096, dklen=20)
    assert out == bytes.fromhex("4b007901b765489abead49d926f721d065a429c1")
    assert hashlib.pbkdf2_hmac("sha1", b"wrong", b"salt", 4096, dklen=20) != out
    print("c115_rfc6070_pbkdf2_hmac_sha1_conformance: hashlib PBKDF2-HMAC-SHA1 matched RFC 6070 §2 byte-for-byte PASS")
    return {"challenge": "C115", "status": "PASS"}


if __name__ == "__main__":
    main()
