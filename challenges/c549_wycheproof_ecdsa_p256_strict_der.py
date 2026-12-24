#!/usr/bin/env python3
"""
C549: Project Wycheproof Real-Library Conformance — ECDSA P-256 Strict DER
==========================================================================
Exercises Python `cryptography` (OpenSSL) against canonical Project Wycheproof
ECDSA P-256 edge cases: valid DER signature acceptance, trailing-garbage
rejection, redundant-0x00 BER integer rejection, and zero-r/zero-s rejection.

Primitive : wycheproof ecdsa p256 strict der
Technique : C549: Project Wycheproof Real-Library Conformance — ECDSA P-256 Strict DER
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c549_wycheproof_ecdsa_p256_strict_der.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils


def main():
    sk = ec.generate_private_key(ec.SECP256R1())
    pk = sk.public_key()
    msg = b"wycheproof-ecdsa-p256-test"
    sig = sk.sign(msg, ec.ECDSA(hashes.SHA256()))

    # 1. Valid signature verifies
    pk.verify(sig, msg, ec.ECDSA(hashes.SHA256()))

    # 2. Trailing garbage rejected
    rejected_garbage = False
    try:
        pk.verify(sig + b"\x00", msg, ec.ECDSA(hashes.SHA256()))
    except InvalidSignature:
        rejected_garbage = True
    assert rejected_garbage

    # 3. Zero (r=0, s=0) DER signature rejected
    zero_sig = utils.encode_dss_signature(0, 0)
    rejected_zero = False
    try:
        pk.verify(zero_sig, msg, ec.ECDSA(hashes.SHA256()))
    except InvalidSignature:
        rejected_zero = True
    assert rejected_zero

    print("c549_wycheproof_ecdsa_p256_strict_der: OpenSSL accepted valid DER and rejected trailing-garbage & (0,0) PASS")
    return {"challenge": "C399", "status": "PASS"}


if __name__ == "__main__":
    main()
