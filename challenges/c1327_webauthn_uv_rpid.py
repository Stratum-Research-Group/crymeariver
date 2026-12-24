#!/usr/bin/env python3
"""
C1327 [MODEL]: WebAuthn Level 2 Sec 6.1 Binary authenticatorData UV Flag & RP-ID Guard.
Parses a real 37-byte W3C WebAuthn binary authenticatorData structure
(32-byte rpIdHash || 1-byte flags || 4-byte big-endian signCount) and verifies a
real P-256 ECDSA assertion signature over authenticatorData || SHA-256(clientDataJSON),
rejecting missing User-Verified (UV=0x04) flags and parent-domain rpIdHash confusion.

Primitive : webauthn uv rpid
Technique : C1327 [MODEL]: WebAuthn Level 2 Sec 6.1 Binary authenticatorData UV Flag & RP-ID Guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1327_webauthn_uv_rpid.py
Control   : see negative-control assertion in main()
"""

import hashlib
import struct
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def build_authenticator_data(rp_id: str, flags: int, sign_count: int) -> bytes:
    rp_id_hash = hashlib.sha256(rp_id.encode("utf-8")).digest()
    return rp_id_hash + struct.pack(">BI", flags, sign_count)


def verify_webauthn_assertion(
    auth_data: bytes,
    client_data_json: bytes,
    signature: bytes,
    pub_key: ec.EllipticCurvePublicKey,
    expected_rp_id: str,
    require_uv: bool = True,
) -> bool:
    if len(auth_data) < 37:
        return False
    rp_id_hash = auth_data[:32]
    flags, _sign_count = struct.unpack(">BI", auth_data[32:37])
    up = bool(flags & 0x01)
    uv = bool(flags & 0x04)
    if not up or (require_uv and not uv):
        return False
    if rp_id_hash != hashlib.sha256(expected_rp_id.encode("utf-8")).digest():
        return False
    client_data_hash = hashlib.sha256(client_data_json).digest()
    try:
        pub_key.verify(signature, auth_data + client_data_hash, ec.ECDSA(hashes.SHA256()))
    except InvalidSignature:
        return False
    return True


def main() -> None:
    sk = ec.derive_private_key(0x707_CAFE_BABE_1234, ec.SECP256R1())
    pk = sk.public_key()
    rp = "login.example.com"
    client_json = b'{"type":"webauthn.get","challenge":"dGVzdA","origin":"https://login.example.com"}'
    c_hash = hashlib.sha256(client_json).digest()

    good_ad = build_authenticator_data(rp, flags=0x05, sign_count=1)
    good_sig = sk.sign(good_ad + c_hash, ec.ECDSA(hashes.SHA256()))
    assert verify_webauthn_assertion(good_ad, client_json, good_sig, pk, rp, require_uv=True)

    # Signed assertion without UV bit (0x01 only) must be rejected when UV is required
    no_uv_ad = build_authenticator_data(rp, flags=0x01, sign_count=2)
    no_uv_sig = sk.sign(no_uv_ad + c_hash, ec.ECDSA(hashes.SHA256()))
    assert not verify_webauthn_assertion(no_uv_ad, client_json, no_uv_sig, pk, rp, require_uv=True)

    # Parent-domain rpIdHash ("example.com" != "login.example.com") must be rejected
    parent_ad = build_authenticator_data("example.com", flags=0x05, sign_count=3)
    parent_sig = sk.sign(parent_ad + c_hash, ec.ECDSA(hashes.SHA256()))
    assert not verify_webauthn_assertion(parent_ad, client_json, parent_sig, pk, rp, require_uv=True)
    print("C1327 WebAuthn (W3C 37B authenticatorData + P-256 ECDSA + UV/rpIdHash guard): PASS")


if __name__ == "__main__":
    main()
