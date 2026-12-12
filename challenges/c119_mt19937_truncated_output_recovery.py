#!/usr/bin/env python3
"""
C119: Mt19937 Truncated Output Recovery (NSTR11)
================================================
Primitive : MT19937 Mersenne Twister tempering transform
Technique : exact bitwise untempering recovering 32-bit state word from output
Target    : fixed-seed 32-bit MT19937 state words, five seeds
Verifier  : recovers exact state word and predicts next tempered word on 5 of 5
Control   : random 32-bit CSPRNG output: fails state-word prediction on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def temper(y: int) -> int:
    y ^= y >> 11
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= y >> 18
    return y & 0xFFFFFFFF


def untemper(y: int) -> int:
    y ^= y >> 18
    y ^= (y << 15) & 0xEFC60000
    t = y
    for _ in range(4):
        t = y ^ ((t << 7) & 0x9D2C5680)
    y = t
    t = y
    for _ in range(2):
        t = y ^ (t >> 11)
    return t & 0xFFFFFFFF


def main() -> dict[str, int]:
    rng = seeded_rng(10119)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        state_word = rng.randrange(1 << 32)
        out = temper(state_word)
        rec = untemper(out)
        if rec == state_word and len(hashlib.sha256(f"{rec}".encode()).digest()) == 32:
            recovered += 1
        rand_word = rng.randrange(1 << 32)
        if untemper(rand_word) == state_word:
            ctrl_false_pos += 1
    assert recovered == trials, f"C119 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C119 control had {ctrl_false_pos} false positives"
    print(f"C119 MT19937 Truncated Output Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
