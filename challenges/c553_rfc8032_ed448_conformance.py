#!/usr/bin/env python3
"""
C553: RFC 8032 Ed448 Signature Conformance & Tamper Rejection
=============================================================
Verifies OpenSSL Ed448 signing, verification, and 1-bit signature tamper rejection.
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed448


def main():
    sk = ed448.Ed448PrivateKey.generate()
    sig = sk.sign(b"rfc8032-ed448-msg")
    sk.public_key().verify(sig, b"rfc8032-ed448-msg")
    bad = False
    try:
        sk.public_key().verify(sig[:-1] + bytes([sig[-1] ^ 1]), b"rfc8032-ed448-msg")
    except InvalidSignature:
        bad = True
    assert len(sig) == 114
    assert bad
    print("c553_rfc8032_ed448_conformance: OpenSSL Ed448 verified signature & rejected 1-bit tamper PASS")
    return {"challenge": "C403", "status": "PASS"}


if __name__ == "__main__":
    main()
