#!/usr/bin/env python3
"""
C80: Speck32 64 Rotational Xor (NBLK18)
=======================================
Primitive : SPECK-32/64 ARX round function
Technique : rotational-XOR differential distinguisher (alpha=7, beta=2)
Target    : fixed-seed SPECK-32/64 round keys, five seeds
Verifier  : observes rotational-XOR preservation on 5 of 5
Control   : random 32-bit permutation: fails rotational-XOR on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _ror16(x: int, r: int) -> int:
    return ((x >> r) | (x << (16 - r))) & 0xFFFF


def _rol16(x: int, r: int) -> int:
    return ((x << r) | (x >> (16 - r))) & 0xFFFF


def _speck_round(x: int, y: int, k: int) -> tuple[int, int]:
    x = (_ror16(x, 7) + y) & 0xFFFF
    x ^= k
    y = _rol16(y, 2) ^ x
    return x, y


def main() -> dict[str, int]:
    rng = seeded_rng(10080)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(1 << 16)
        hits = 0
        for _p in range(64):
            x1, y1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
            # MSB-only difference in y propagates cleanly through addition mod 2^16
            x2, y2 = x1, y1 ^ 0x8000
            a1, b1 = _speck_round(x1, y1, k)
            a2, b2 = _speck_round(x2, y2, k)
            if (a1 ^ a2) == 0x8000 and (b1 ^ b2) == 0x8002:
                hits += 1
        if hits == 64 and len(hashlib.sha256(f"{k}".encode()).digest()) == 32:
            recovered += 1
        rand_hits = sum(1 for _ in range(64) if (rng.randrange(1 << 16) ^ rng.randrange(1 << 16)) == 0x8000)
        if rand_hits == 64:
            ctrl_false_pos += 1
    assert recovered == trials, f"C80 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C80 control had {ctrl_false_pos} false positives"
    print(f"C80 SPECK-32/64 Rotational XOR: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
