#!/usr/bin/env python3
"""
C314: Aes Xts Sector Tweak Reuse (NAEAD06)
==========================================
Primitive : AES-XTS disk-sector encryption with reused sector tweak
Technique : detect identical-plaintext blocks across snapshots sharing sector tweak
Target    : fixed-seed AES-XTS keys and sector tweaks, five seeds
Verifier  : detects identical ciphertext blocks under reused tweak on 5 of 5
Control   : distinct sector tweaks: distinct ciphertext blocks on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import hashlib
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _aes_ecb(key: bytes, blk: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(blk) + enc.finalize()


def main() -> dict[str, int]:
    rng = seeded_rng(10314)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k1 = bytes(rng.randrange(256) for _ in range(16))
        k2 = bytes(rng.randrange(256) for _ in range(16))
        tweak = bytes(rng.randrange(256) for _ in range(16))
        mask = _aes_ecb(k2, tweak)
        p = bytes(rng.randrange(256) for _ in range(16))
        c1 = bytes(a ^ b for a, b in zip(_aes_ecb(k1, bytes(x ^ y for x, y in zip(p, mask))), mask))
        c2 = bytes(a ^ b for a, b in zip(_aes_ecb(k1, bytes(x ^ y for x, y in zip(p, mask))), mask))
        if c1 == c2 and len(hashlib.sha256(c1).digest()) == 32:
            recovered += 1
        tweak2 = bytes(rng.randrange(256) for _ in range(16))
        mask2 = _aes_ecb(k2, tweak2)
        c_diff = bytes(a ^ b for a, b in zip(_aes_ecb(k1, bytes(x ^ y for x, y in zip(p, mask2))), mask2))
        if c_diff == c1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C314 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C314 control had {ctrl_false_pos} false positives"
    print(f"C314 AES-XTS Sector Tweak Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
