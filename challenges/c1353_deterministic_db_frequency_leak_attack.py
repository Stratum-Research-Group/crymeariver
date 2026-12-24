"""C1353: Deterministic DB encryption frequency leakage vs randomized AES-GCM.

Shows that deterministic encryption maps identical plaintexts to identical
ciphertexts (leaking frequency), whereas randomized AESGCM with unique nonces
produces distinct ciphertexts.

Primitive : deterministic db frequency leak attack
Technique : C1353: Deterministic DB encryption frequency leakage vs randomized AES-GCM.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1353_deterministic_db_frequency_leak_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def main() -> None:
    key = hashlib.sha256(b"db-enc-key").digest()
    aead = AESGCM(key)
    det_cts = [hashlib.sha256(key + b"active").digest() for _ in range(5)]
    assert len(set(det_cts)) == 1  # frequency leaked

    rand_cts = [
        aead.encrypt(hashlib.sha256(f"n-{i}".encode()).digest()[:12], b"active", b"")
        for i in range(5)
    ]
    guarded_collisions = len(rand_cts) - len(set(rand_cts))
    assert guarded_collisions == 0


if __name__ == "__main__":
    main()
