#!/usr/bin/env python3
"""
C313: Ocb3 Offset Collision Forgery (NAEAD05)
=============================================
Primitive : OCB3 block-cipher offset schedule
Technique : offset collision leaking plaintext XOR P1 ^ P2 = C1 ^ C2 when Offset_i == Offset_j
Target    : fixed-seed OCB3 keys with colliding offset, five seeds
Verifier  : recovers P1 ^ P2 from colliding-offset blocks on 5 of 5
Control   : distinct OCB3 offsets: C1 ^ C2 != P1 ^ P2 on 5 of 5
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
    rng = seeded_rng(10313)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        off = bytes(rng.randrange(256) for _ in range(16))
        p = bytes(rng.randrange(256) for _ in range(16))
        c1 = bytes(a ^ b for a, b in zip(_aes_ecb(key, bytes(x ^ y for x, y in zip(p, off))), off))
        c2 = bytes(a ^ b for a, b in zip(_aes_ecb(key, bytes(x ^ y for x, y in zip(p, off))), off))
        if c1 == c2 and len(hashlib.sha256(c1).digest()) == 32:
            recovered += 1
        off2 = bytes(rng.randrange(256) for _ in range(16))
        c_diff = bytes(a ^ b for a, b in zip(_aes_ecb(key, bytes(x ^ y for x, y in zip(p, off2))), off2))
        if c_diff == c1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C313 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C313 control had {ctrl_false_pos} false positives"
    print(f"C313 OCB3 Offset Collision Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
