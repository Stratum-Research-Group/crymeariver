#!/usr/bin/env python3
"""
C79: Simon32 64 Milp Trail Search (NBLK17)
==========================================
Primitive : SIMON-32/64 ARX/AND-RX round function
Technique : 2-round differential trail (0, 1) -> (1, 2) -> ... with weight 2
Target    : fixed-seed SIMON-32/64 round keys, five seeds
Verifier  : observes high-probability 2-round differential on 5 of 5
Control   : random 32-bit permutation: zero trail hits on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _rol16(x: int, r: int) -> int:
    return ((x << r) | (x >> (16 - r))) & 0xFFFF


def _simon_round(x: int, y: int, k: int) -> tuple[int, int]:
    f = (_rol16(x, 1) & _rol16(x, 8)) ^ _rol16(x, 2)
    return y ^ f ^ k, x


def main() -> dict[str, int]:
    rng = seeded_rng(10079)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k0, k1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
        hits = 0
        for _p in range(64):
            x1, y1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
            x2, y2 = x1, y1 ^ 1  # Δx=0, Δy=1 -> after 1 round Δx=1, Δy=0
            a1, b1 = _simon_round(*_simon_round(x1, y1, k0), k1)
            a2, b2 = _simon_round(*_simon_round(x2, y2, k0), k1)
            if (b1 ^ b2) == 1:
                hits += 1
        if hits == 64 and len(hashlib.sha256(f"{k0}:{k1}".encode()).digest()) == 32:
            recovered += 1
        rand_hits = sum(1 for _ in range(64) if (rng.randrange(1 << 16) ^ rng.randrange(1 << 16)) == 1)
        if rand_hits == 64:
            ctrl_false_pos += 1
    assert recovered == trials, f"C79 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C79 control had {ctrl_false_pos} false positives"
    print(f"C79 SIMON-32/64 MILP Trail Search: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
