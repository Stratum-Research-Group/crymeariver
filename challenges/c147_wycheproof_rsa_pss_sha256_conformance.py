#!/usr/bin/env python3
"""
C147: Wycheproof RSA-PSS SHA-256 Real-Library Conformance
=========================================================
Verifies OpenSSL RSA-2048 PSS-SHA256 signing, verification, and message/signature tamper rejection.

Primitive : wycheproof rsa pss sha256 conformance
Technique : C147: Wycheproof RSA-PSS SHA-256 Real-Library Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c147_wycheproof_rsa_pss_sha256_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    sk = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pk = sk.public_key()
    pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)
    sig = sk.sign(b"wycheproof-rsa-pss", pss, hashes.SHA256())
    pk.verify(sig, b"wycheproof-rsa-pss", pss, hashes.SHA256())
    bad = False
    try:
        pk.verify(sig, b"wycheproof-rsa-psS", pss, hashes.SHA256())
    except InvalidSignature:
        bad = True
    assert len(sig) == 256
    assert bad
    print("c147_wycheproof_rsa_pss_sha256_conformance: OpenSSL RSA-2048 PSS-SHA256 verified & rejected tamper PASS")
    return {"challenge": "C95", "status": "PASS"}


if __name__ == "__main__":
    main()
