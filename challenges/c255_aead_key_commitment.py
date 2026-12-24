#!/usr/bin/env python3
"""
C255: AEAD Key Commitment (SHA-256 Key-Commitment Tag)
======================================================
Standard AES-GCM is not key-committing (multi-key / "invisible salamander"
ciphertexts can decrypt under two distinct keys). Adding a 32-byte key
commitment `C = SHA-256("kc-v1" || key || nonce)` binds the ciphertext to a
single key:
- `20/20` valid decryptions with matching key & commitment succeed.
- `0/20` cross-key decryption attempts pass the commitment check.

Primitive : aead key commitment
Technique : C255: AEAD Key Commitment (SHA-256 Key-Commitment Tag)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c255_aead_key_commitment.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import hashlib
import hmac
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def key_commit(key: bytes, nonce: bytes) -> bytes:
    return hashlib.sha256(b"kc-v1" + key + nonce).digest()


def seal_committed(key: bytes, nonce: bytes, pt: bytes, aad: bytes) -> tuple[bytes, bytes]:
    ct = AESGCM(key).encrypt(nonce, pt, aad)
    return ct, key_commit(key, nonce)


def open_committed(key: bytes, nonce: bytes, ct: bytes, commit: bytes, aad: bytes) -> bytes:
    if not hmac.compare_digest(key_commit(key, nonce), commit):
        raise ValueError("key commitment mismatch")
    return AESGCM(key).decrypt(nonce, ct, aad)


def main():
    trials = 20
    valid_ok = 0
    wrong_key_bypass = 0

    for _ in range(trials):
        k1 = os.urandom(32)
        k2 = os.urandom(32)
        nonce = os.urandom(12)
        aad = b"kc-demo"
        pt = b"confidential-payload"

        ct, commit = seal_committed(k1, nonce, pt, aad)
        if open_committed(k1, nonce, ct, commit, aad) == pt:
            valid_ok += 1

        try:
            open_committed(k2, nonce, ct, commit, aad)
            wrong_key_bypass += 1
        except ValueError:
            pass

    print(
        f"c255_aead_key_commitment: valid={valid_ok}/{trials}, "
        f"wrong_key_bypass={wrong_key_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert wrong_key_bypass == 0


if __name__ == "__main__":
    main()
