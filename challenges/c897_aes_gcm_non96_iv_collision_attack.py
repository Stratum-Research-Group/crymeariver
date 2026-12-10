"""C897: AES-GCM non-96-bit IV length policy and GHASH J0 guard.

Encrypts with cryptography's AESGCM using a standard 12-byte (96-bit) IV,
and demonstrates that a strict 96-bit IV guard rejects non-12-byte IVs that
fall back to GHASH(IV) J0 derivation.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"


def encrypt_gcm_strict(key: bytes, iv: bytes, pt: bytes) -> bytes | None:
    if len(iv) != 12:
        return None
    return AESGCM(key).encrypt(iv, pt, b"aad")


def main() -> None:
    key = hashlib.sha256(b"aes-gcm-key").digest()
    for i in range(5):
        iv12 = hashlib.sha256(f"iv-{i}".encode()).digest()[:12]
        assert encrypt_gcm_strict(key, iv12, b"payload") is not None

    guarded_non96 = encrypt_gcm_strict(key, b"0" * 16, b"payload")
    assert guarded_non96 is None


if __name__ == "__main__":
    main()
