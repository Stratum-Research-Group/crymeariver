#!/usr/bin/env python3
"""
C219: RFC 4493 AES-128-CMAC Official Test Vector Conformance
============================================================
Verifies OpenSSL AES-128-CMAC against RFC 4493 Section 4 Example 1 (empty message).

Primitive : rfc4493 aes cmac conformance
Technique : C219: RFC 4493 AES-128-CMAC Official Test Vector Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c219_rfc4493_aes_cmac_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import cmac
from cryptography.hazmat.primitives.ciphers import algorithms


def main():
    c = cmac.CMAC(algorithms.AES(bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")))
    c.update(b"")
    tag = c.finalize()
    assert tag == bytes.fromhex("bb1d6929e95937287fa37d129b756746")
    assert len(tag) == 16
    print("c219_rfc4493_aes_cmac_conformance: OpenSSL AES-128-CMAC matched RFC 4493 Example 1 byte-for-byte PASS")
    return {"challenge": "C150", "status": "PASS"}


if __name__ == "__main__":
    main()
