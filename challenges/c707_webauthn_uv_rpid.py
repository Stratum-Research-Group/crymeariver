#!/usr/bin/env python3
"""C707: Passkey / WebAuthn User-Verification (uv) Flag & RP-ID Confusion."""

import hashlib


def verify_webauthn(auth_data_flags: int, rp_id_hash: bytes, expected_rp_id: str, require_uv: bool) -> bool:
    up = bool(auth_data_flags & 0x01)
    uv = bool(auth_data_flags & 0x04)
    if not up or (require_uv and not uv):
        return False
    return rp_id_hash == hashlib.sha256(expected_rp_id.encode()).digest()


def main():
    rp = "app.example.com"
    rp_hash = hashlib.sha256(rp.encode()).digest()
    evil_hash = hashlib.sha256(b"example.com").digest()

    assert verify_webauthn(0x05, rp_hash, rp, require_uv=True)
    assert not verify_webauthn(0x01, rp_hash, rp, require_uv=True)
    assert not verify_webauthn(0x05, evil_hash, rp, require_uv=True)
    print("C707 WebAuthn uv & RP-ID: missing uv & parent-domain rpIdHash rejected PASS")


if __name__ == "__main__":
    main()
