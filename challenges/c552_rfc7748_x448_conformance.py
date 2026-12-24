#!/usr/bin/env python3
"""
C552: RFC 7748 X448 Key Exchange Conformance & Low-Order Rejection
==================================================================
Verifies OpenSSL X448 Diffie-Hellman agreement and rejection of all-zero low-order public key.

Primitive : rfc7748 x448 conformance
Technique : C552: RFC 7748 X448 Key Exchange Conformance & Low-Order Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c552_rfc7748_x448_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.asymmetric import x448


def main():
    a = x448.X448PrivateKey.generate()
    b = x448.X448PrivateKey.generate()
    assert a.exchange(b.public_key()) == b.exchange(a.public_key())
    bad = False
    try:
        a.exchange(x448.X448PublicKey.from_public_bytes(b"\x00" * 56))
    except ValueError:
        bad = True
    assert bad
    print("c552_rfc7748_x448_conformance: OpenSSL X448 matched DH agreement & rejected all-zero point PASS")
    return {"challenge": "C402", "status": "PASS"}


if __name__ == "__main__":
    main()
