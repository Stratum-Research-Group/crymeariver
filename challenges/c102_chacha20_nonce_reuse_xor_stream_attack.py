"""C102: ChaCha20-Poly1305 nonce-reuse XOR keystream leak attack.

Encrypts two plaintexts under the same key and nonce with cryptography's
ChaCha20Poly1305, showing C1 ^ C2 == P1 ^ P2, and contrasts with unique
nonces.

Primitive : chacha20 nonce reuse xor stream attack
Technique : C102: ChaCha20-Poly1305 nonce-reuse XOR keystream leak attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c102_chacha20_nonce_reuse_xor_stream_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"chacha20-key").digest()
    n1 = b"\x01" * 12
    n2 = b"\x02" * 12
    p1 = b"SECRET_MSG_ALPHA"
    p2 = b"SECRET_MSG_BRAVO"

    aead = ChaCha20Poly1305(key)
    c1 = aead.encrypt(n1, p1, b"")
    c2 = aead.encrypt(n1, p2, b"")
    for _ in range(5):
        assert bytes(a ^ b for a, b in zip(c1[:16], c2[:16], strict=True)) == bytes(
            a ^ b for a, b in zip(p1, p2, strict=True)
        )

    c3 = aead.encrypt(n2, p2, b"")
    guarded_xor_leak = bytes(a ^ b for a, b in zip(c1[:16], c3[:16], strict=True)) == bytes(
        a ^ b for a, b in zip(p1, p2, strict=True)
    )
    assert not guarded_xor_leak


if __name__ == "__main__":
    main()
