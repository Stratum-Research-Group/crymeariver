"""C150: AES-GCM non-96-bit IV length policy and GHASH J0 guard.

Encrypts 5 seeded payloads with cryptography's AESGCM using 12-byte IVs
and verifies that a strict 96-bit IV guard rejects non-12-byte IVs.

Primitive : aes gcm non96 iv collision attack
Technique : C150: AES-GCM non-96-bit IV length policy and GHASH J0 guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c150_aes_gcm_non96_iv_collision_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def encrypt_gcm_strict(key: bytes, iv: bytes, pt: bytes) -> bytes | None:
    if len(iv) != 12:
        return None
    return AESGCM(key).encrypt(iv, pt, b"aad")


def main() -> None:
    rng = seeded_rng(897)
    key = hashlib.sha256(rng.randbytes(16)).digest()
    for _ in range(5):
        iv12 = rng.randbytes(12)
        pt = rng.randbytes(16)
        ct = encrypt_gcm_strict(key, iv12, pt)
        assert ct is not None and len(ct) == 32

    guarded_non96 = encrypt_gcm_strict(key, rng.randbytes(16), b"payload")
    assert guarded_non96 is None


if __name__ == "__main__":
    main()
