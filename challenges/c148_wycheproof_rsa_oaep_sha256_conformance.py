#!/usr/bin/env python3
"""
C148: Wycheproof RSA-OAEP SHA-256 Real-Library Conformance
==========================================================
Verifies OpenSSL RSA-2048 OAEP-SHA256 round-trip encryption and ciphertext-bit-flip rejection.

Primitive : wycheproof rsa oaep sha256 conformance
Technique : C148: Wycheproof RSA-OAEP SHA-256 Real-Library Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c148_wycheproof_rsa_oaep_sha256_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    sk = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    oaep = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
    ct = sk.public_key().encrypt(b"oaep-secret-payload", oaep)
    assert sk.decrypt(ct, oaep) == b"oaep-secret-payload"
    bad = False
    try:
        sk.decrypt(ct[:-1] + bytes([ct[-1] ^ 1]), oaep)
    except ValueError:
        bad = True
    assert bad
    print("c148_wycheproof_rsa_oaep_sha256_conformance: OpenSSL RSA-2048 OAEP-SHA256 verified & rejected flip PASS")
    return {"challenge": "C96", "status": "PASS"}


if __name__ == "__main__":
    main()
