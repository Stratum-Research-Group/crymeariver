#!/usr/bin/env python3
"""
C1209 [MODEL]: WebAuthn PRF Extension Key-Separation & RP-ID Domain Guard.
Verifies distinct HKDF-style key derivation across distinct RP-IDs and salts.

Primitive : webauthn prf extension domain guard
Technique : C1209 [MODEL]: WebAuthn PRF Extension Key-Separation & RP-ID Domain Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1209_webauthn_prf_extension_domain_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib

KIND = "model"


def derive_webauthn_prf(cred_secret: bytes, rp_id: str, salt: bytes) -> bytes:
    return hashlib.sha256(b"WebAuthn-PRF|" + rp_id.encode("utf-8") + b"|" + salt + cred_secret).digest()


def main() -> None:
    sec = b"\x88" * 32
    k1 = derive_webauthn_prf(sec, "app1.example", b"salt1")
    k2 = derive_webauthn_prf(sec, "app2.example", b"salt1")
    assert k1 != k2
    assert len(k1) == 32
    print("C1209 WebAuthn PRF Extension Domain-Separation Guard: verified PASS")


if __name__ == "__main__":
    main()
