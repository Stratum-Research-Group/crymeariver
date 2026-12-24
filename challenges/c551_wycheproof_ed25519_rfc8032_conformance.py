#!/usr/bin/env python3
"""
C551: RFC 8032 / Wycheproof Ed25519 Real-Library Conformance
============================================================
Verifies OpenSSL Ed25519 against RFC 8032 §7.1 test vector 1 and rejects 1-bit signature mutations.

Primitive : wycheproof ed25519 rfc8032 conformance
Technique : C551: RFC 8032 / Wycheproof Ed25519 Real-Library Conformance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c551_wycheproof_ed25519_rfc8032_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519


def main():
    sk = ed25519.Ed25519PrivateKey.from_private_bytes(
        bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    )
    exp_pk = bytes.fromhex("d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
    exp_sig = bytes.fromhex(
        "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
        "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"
    )
    assert sk.public_key().public_bytes_raw() == exp_pk
    sig = sk.sign(b"")
    assert sig == exp_sig
    sk.public_key().verify(sig, b"")
    bad = False
    try:
        sk.public_key().verify(sig[:-1] + bytes([sig[-1] ^ 1]), b"")
    except InvalidSignature:
        bad = True
    assert bad
    print("c551_wycheproof_ed25519_rfc8032_conformance: OpenSSL Ed25519 matched RFC 8032 §7.1 & rejected tamper PASS")
    return {"challenge": "C401", "status": "PASS"}


if __name__ == "__main__":
    main()
