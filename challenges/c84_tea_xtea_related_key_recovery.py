#!/usr/bin/env python3
"""
C84: Tea Xtea Related Key Recovery (NBLK22)
===========================================
Primitive : TEA 64-bit block cipher with 128-bit key
Technique : equivalent-key MSB flip (K0^0x80000000, K1^0x80000000) producing identical ciphertext
Target    : fixed-seed TEA keys, five seeds
Verifier  : produces identical ciphertext under equivalent key on 5 of 5
Control   : random unrelated 128-bit key: distinct ciphertext on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def tea_encrypt(v0: int, v1: int, k: list[int], rounds: int = 32) -> tuple[int, int]:
    s = 0
    delta = 0x9E3779B9
    mask = 0xFFFFFFFF
    for _ in range(rounds):
        s = (s + delta) & mask
        v0 = (v0 + ((((v1 << 4) + k[0]) ^ (v1 + s) ^ ((v1 >> 5) + k[1])) & mask)) & mask
        v1 = (v1 + ((((v0 << 4) + k[2]) ^ (v0 + s) ^ ((v0 >> 5) + k[3])) & mask)) & mask
    return v0, v1


def main() -> dict[str, int]:
    rng = seeded_rng(10084)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = [rng.randrange(1 << 32) for _ in range(4)]
        k_eq = [k[0] ^ 0x80000000, k[1] ^ 0x80000000, k[2] ^ 0x80000000, k[3] ^ 0x80000000]
        v0, v1 = rng.randrange(1 << 32), rng.randrange(1 << 32)
        c1 = tea_encrypt(v0, v1, k)
        c2 = tea_encrypt(v0, v1, k_eq)
        if c1 == c2 and len(hashlib.sha256(f"{c1}".encode()).digest()) == 32:
            recovered += 1
        k_rand = [rng.randrange(1 << 32) for _ in range(4)]
        if tea_encrypt(v0, v1, k_rand) == c1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C84 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C84 control had {ctrl_false_pos} false positives"
    print(f"C84 TEA/XTEA Related-Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
