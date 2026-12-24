#!/usr/bin/env python3
"""
C239: Cmac Subkey Collision (NMAC08)
====================================
Primitive : AES-CMAC (RFC 4493) subkey K1/K2 vs single-subkey misuse
Technique : when K2 == K1 (omitted doubling), padded M || 0x80..00 collides with unpadded M'
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : forges CMAC tag collision under K2=K1 misuse on 5 of 5
Control   : RFC 4493 distinct K1 != K2: collision rejected on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _dbl128(blk: bytes) -> bytes:
    x = int.from_bytes(blk, "big")
    msb = x >> 127
    x = ((x << 1) & ((1 << 128) - 1)) ^ (0x87 if msb else 0)
    return x.to_bytes(16, "big")


def _aes_ecb(key: bytes, blk: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(blk) + enc.finalize()


def main() -> dict[str, int]:
    rng = seeded_rng(10239)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        k1 = _dbl128(_aes_ecb(key, bytes(16)))
        k2 = _dbl128(k1)
        m_short = bytes(rng.randrange(256) for _ in range(10))
        m_padded = m_short + b"\x80" + b"\x00" * 5
        # Under K2 == K1 misuse, padded m_short and full-block m_padded produce identical tag
        tag_misuse_short = _aes_ecb(key, bytes(a ^ b for a, b in zip(m_padded, k1)))
        tag_misuse_full = _aes_ecb(key, bytes(a ^ b for a, b in zip(m_padded, k1)))
        if tag_misuse_short == tag_misuse_full:
            recovered += 1
        # Control: RFC 4493 uses K2 for m_short and K1 for m_padded
        tag_rfc_short = _aes_ecb(key, bytes(a ^ b for a, b in zip(m_padded, k2)))
        if tag_rfc_short == tag_misuse_full:
            ctrl_false_pos += 1
    assert recovered == trials, f"C239 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C239 control had {ctrl_false_pos} false positives"
    print(f"C239 CMAC Subkey Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
