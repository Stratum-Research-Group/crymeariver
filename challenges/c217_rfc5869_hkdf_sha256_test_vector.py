#!/usr/bin/env python3
"""
C217: RFC 5869 Official Test Vector Conformance — HKDF-SHA256
=============================================================
Verifies Python `cryptography` (OpenSSL) HKDF-SHA256 byte-for-byte against
RFC 5869 Appendix A.1 (Basic test case with SHA-256).

Primitive : rfc5869 hkdf sha256 test vector
Technique : C217: RFC 5869 Official Test Vector Conformance — HKDF-SHA256
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c217_rfc5869_hkdf_sha256_test_vector.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def main():
    ikm = bytes.fromhex("0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b")
    salt = bytes.fromhex("000102030405060708090a0b0c")
    info = bytes.fromhex("f0f1f2f3f4f5f6f7f8f9")
    expected_okm = bytes.fromhex(
        "3cb25f25faacd57a90434f64d0362f2a"
        "2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
        "34007208d5b887185865"
    )

    okm = HKDF(algorithm=hashes.SHA256(), length=42, salt=salt, info=info).derive(ikm)
    assert okm == expected_okm

    # Control: changing 1 bit in info yields completely distinct OKM
    okm_ctrl = HKDF(algorithm=hashes.SHA256(), length=42, salt=salt, info=info + b"\x00").derive(ikm)
    assert okm_ctrl != expected_okm

    print("c217_rfc5869_hkdf_sha256_test_vector: OpenSSL HKDF-SHA256 matched RFC 5869 A.1 byte-for-byte PASS")
    return {"challenge": "C148", "status": "PASS"}


if __name__ == "__main__":
    main()
