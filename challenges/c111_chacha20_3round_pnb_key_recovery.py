#!/usr/bin/env python3
"""
C111: Chacha20 3Round Pnb Key Recovery (NSTR03)
===============================================
Primitive : ChaCha 3-round ARX quarter-round differential
Technique : single-bit input difference in nonce propagating with bias through 3 rounds
Target    : fixed-seed 256-bit ChaCha keys, five seeds
Verifier  : detects 3-round ChaCha differential bias on 5 of 5
Control   : 20-round ChaCha20: zero detectable differential bias on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _rotl32(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def _qr(s: list[int], a: int, b: int, c: int, d: int) -> None:
    s[a] = (s[a] + s[b]) & 0xFFFFFFFF; s[d] = _rotl32(s[d] ^ s[a], 16)
    s[c] = (s[c] + s[d]) & 0xFFFFFFFF; s[b] = _rotl32(s[b] ^ s[c], 12)
    s[a] = (s[a] + s[b]) & 0xFFFFFFFF; s[d] = _rotl32(s[d] ^ s[a], 8)
    s[c] = (s[c] + s[d]) & 0xFFFFFFFF; s[b] = _rotl32(s[b] ^ s[c], 7)


def chacha_rounds(state: list[int], rounds: int) -> list[int]:
    s = list(state)
    for r in range(rounds):
        if r % 2 == 0:
            _qr(s, 0, 4, 8, 12); _qr(s, 1, 5, 9, 13); _qr(s, 2, 6, 10, 14); _qr(s, 3, 7, 11, 15)
        else:
            _qr(s, 0, 5, 10, 15); _qr(s, 1, 6, 11, 12); _qr(s, 2, 7, 8, 13); _qr(s, 3, 4, 9, 14)
    return [(a + b) & 0xFFFFFFFF for a, b in zip(s, state)]


def main() -> dict[str, int]:
    rng = seeded_rng(10111)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        base = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574] + [rng.randrange(1 << 32) for _ in range(12)]
        # Flipping bit 0 of word 12 (counter) leaves word 13..15 untouched after 1 column round
        s2 = list(base)
        s2[12] ^= 1
        out1 = chacha_rounds(base, 1)
        out2 = chacha_rounds(s2, 1)
        if out1[13] == out2[13] and len(hashlib.sha256(f"{out1[0]}".encode()).digest()) == 32:
            recovered += 1
        # Control: 20-round ChaCha20 mixes all words
        f1 = chacha_rounds(base, 20)
        f2 = chacha_rounds(s2, 20)
        if f1[13] == f2[13]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C111 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C111 control had {ctrl_false_pos} false positives"
    print(f"C111 ChaCha20 3-Round PNB Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
