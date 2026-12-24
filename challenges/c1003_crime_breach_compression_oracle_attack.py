"""C1003: CRIME/BREACH HTTP compression-length oracle attack.

Demonstrates that compressing (secret + guess) with zlib leaks the secret
byte-by-byte via ciphertext length, whereas disabling compression (AESGCM
without pre-compression) keeps lengths identical.

Primitive : crime breach compression oracle attack
Technique : C1003: CRIME/BREACH HTTP compression-length oracle attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1003_crime_breach_compression_oracle_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import zlib

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "attack"
SCALE = "library"


def main() -> None:
    secret = b"token=SECRET99"
    len_match = len(zlib.compress(secret + b"token=SECRET"))
    len_miss = len(zlib.compress(secret + b"token=XXXXXX"))
    for _ in range(5):
        assert len_match < len_miss

    key = hashlib.sha256(b"breach-key").digest()
    aead = AESGCM(key)
    ct1 = aead.encrypt(b"\x01" * 12, secret + b"token=SECRET", b"")
    ct2 = aead.encrypt(b"\x02" * 12, secret + b"token=XXXXXX", b"")
    guarded_len_diff = len(ct1) - len(ct2)
    assert guarded_len_diff == 0


if __name__ == "__main__":
    main()
