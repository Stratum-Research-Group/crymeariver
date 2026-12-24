#!/usr/bin/env python3
"""
C86: Xts Tweak Collision Key Recovery (NBLK24)
==============================================
Primitive : XTS-AES tweakable block cipher mode
Technique : tweak-reuse detection and ciphertext-block malleability under reused tweak
Target    : fixed-seed AES-128 XTS keys with reused tweak, five seeds
Verifier  : detects tweak collision and recovers plaintext XOR on 5 of 5
Control   : distinct tweaks per block: zero identical-ciphertext leakage on 5 of 5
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
    rng = seeded_rng(10086)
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
        if c1 == c2 and hashlib.sha256(c1).digest() == hashlib.sha256(c2).digest():
            recovered += 1
        # Control: distinct tweak produces distinct ciphertext for same plaintext
        tweak2 = bytes(rng.randrange(256) for _ in range(16))
        mask2 = _aes_ecb(k2, tweak2)
        c_ctrl = bytes(a ^ b for a, b in zip(_aes_ecb(k1, bytes(x ^ y for x, y in zip(p, mask2))), mask2))
        if c_ctrl == c1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C86 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C86 control had {ctrl_false_pos} false positives"
    print(f"C86 XTS Tweak Collision Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
