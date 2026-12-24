"""C297: AES-XTS sector tweak reuse attack.

Encrypts two 32-byte sectors sharing a 16-byte prefix under the same
AES-XTS tweak using cryptography, showing identical first-block ciphertexts,
and contrasts with distinct per-sector tweaks.

Primitive : aes xts sector tweak reuse attack
Technique : C297: AES-XTS sector tweak reuse attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c297_aes_xts_sector_tweak_reuse_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"xts-key").digest()  # 32 bytes for AES-128-XTS
    tweak1 = (1).to_bytes(16, "little")
    tweak2 = (2).to_bytes(16, "little")
    p1 = b"HEADER_BLOCK_001" + b"A" * 16
    p2 = b"HEADER_BLOCK_001" + b"B" * 16

    for _ in range(5):
        c1 = Cipher(algorithms.AES(key), modes.XTS(tweak1)).encryptor().update(p1)
        c2 = Cipher(algorithms.AES(key), modes.XTS(tweak1)).encryptor().update(p2)
        assert c1[:16] == c2[:16]

    c3 = Cipher(algorithms.AES(key), modes.XTS(tweak2)).encryptor().update(p2)
    guarded_tweak_collision = c1[:16] == c3[:16]
    assert not guarded_tweak_collision


if __name__ == "__main__":
    main()
