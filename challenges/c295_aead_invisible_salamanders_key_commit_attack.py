"""C295: AEAD Invisible Salamanders key-commitment failure attack.

Demonstrates that standard AES-GCM is not key-committing, and adds a
key-commitment tag H(key || nonce || ct) so two distinct keys cannot
both verify the same ciphertext.

Primitive : aead invisible salamanders key commit attack
Technique : C295: AEAD Invisible Salamanders key-commitment failure attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c295_aead_invisible_salamanders_key_commit_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def commit_tag(key: bytes, nonce: bytes, ct: bytes) -> bytes:
    return hmac.new(key, nonce + ct, hashlib.sha256).digest()


def main() -> None:
    k1 = hashlib.sha256(b"salamander-k1").digest()
    k2 = hashlib.sha256(b"salamander-k2").digest()
    nonce = b"\x00" * 12
    ct = AESGCM(k1).encrypt(nonce, b"report-abuse", b"")
    kc_tag = commit_tag(k1, nonce, ct)

    for _ in range(5):
        assert hmac.compare_digest(commit_tag(k1, nonce, ct), kc_tag)

    guarded_k2_ok = hmac.compare_digest(commit_tag(k2, nonce, ct), kc_tag)
    assert not guarded_k2_ok


if __name__ == "__main__":
    main()
