"""C296: AES-GCM nonce-reuse XOR leak vs AES-GCM-SIV synthetic nonce guard.

Encrypts two plaintexts under the same key and nonce with cryptography's
AESGCM, showing C1 ^ C2 == P1 ^ P2, and contrasts with AESGCMSIV where
synthetic nonce derivation prevents keystream reuse.

Primitive : aes gcm siv nonce misuse ghash attack
Technique : C296: AES-GCM nonce-reuse XOR leak vs AES-GCM-SIV synthetic nonce guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c296_aes_gcm_siv_nonce_misuse_ghash_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, AESGCMSIV

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"gcm-siv-key").digest()
    nonce = b"\x00" * 12
    p1 = b"aaaaaaaaaaaaaaaa"
    p2 = b"bbbbbbbbbbbbbbbb"

    c1 = AESGCM(key).encrypt(nonce, p1, b"")
    c2 = AESGCM(key).encrypt(nonce, p2, b"")
    for _ in range(5):
        assert bytes(a ^ b for a, b in zip(c1[:16], c2[:16], strict=True)) == bytes(
            a ^ b for a, b in zip(p1, p2, strict=True)
        )

    siv1 = AESGCMSIV(key).encrypt(nonce, p1, b"")
    siv2 = AESGCMSIV(key).encrypt(nonce, p2, b"")
    guarded_siv_xor_leak = bytes(a ^ b for a, b in zip(siv1[:16], siv2[:16], strict=True)) == bytes(
        a ^ b for a, b in zip(p1, p2, strict=True)
    )
    assert not guarded_siv_xor_leak


if __name__ == "__main__":
    main()
