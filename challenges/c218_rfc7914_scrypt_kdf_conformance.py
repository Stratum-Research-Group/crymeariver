#!/usr/bin/env python3
"""
C218: RFC 7914 Scrypt Password KDF Official Vector Conformance
==============================================================
Verifies OpenSSL Scrypt against RFC 7914 Section 12 test vector 1 (N=16, r=1, p=1).

Primitive : rfc7914 scrypt kdf conformance
Technique : C218: RFC 7914 Scrypt Password KDF Official Vector Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c218_rfc7914_scrypt_kdf_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


def main():
    exp = bytes.fromhex(
        "77d6576238657b203b19ca42c18a0497f16b4844e3074ae8dfdffa3fede21442"
        "fcd0069ded0948f8326a753a0fc81f17e8d3e0fb2e0d3628cf35e20c38d18906"
    )
    out = Scrypt(salt=b"", length=64, n=16, r=1, p=1).derive(b"")
    assert out == exp
    assert Scrypt(salt=b'diff', length=64, n=16, r=1, p=1).derive(b'') != exp
    print("c218_rfc7914_scrypt_kdf_conformance: OpenSSL Scrypt matched RFC 7914 §12 vector 1 byte-for-byte PASS")
    return {"challenge": "C149", "status": "PASS"}


if __name__ == "__main__":
    main()
