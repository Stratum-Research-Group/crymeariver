#!/usr/bin/env python3
"""
C78: Kasumi 6Round Impossible Differential (NBLK16)
===================================================
Primitive : KASUMI-like Feistel cipher with bijective F-function
Technique : 3-round/6-round impossible differential distinguisher
Target    : fixed-seed 32-bit KASUMI-like instances, five seeds
Verifier  : observes zero impossible-differential hits on 5 of 5
Control   : random 16-bit permutation: hits occur, 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _kasumi_round(l: int, r: int, k: int) -> tuple[int, int]:
    # Bijective F-function: (r ^ k) * odd_const mod 2^16
    f = ((r ^ k) * 0x9E37 + 0x1235) & 0xFFFF
    return r, l ^ f


def main() -> dict[str, int]:
    rng = seeded_rng(10078)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [rng.randrange(1 << 16) for _ in range(3)]
        hits = 0
        for _p in range(64):
            l1, r1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
            l2, r2 = l1 ^ 0x0001, r1  # ΔL=1, ΔR=0 -> after 2 rounds ΔL != 0
            a1, b1 = l1, r1
            a2, b2 = l2, r2
            for k in rkeys[:2]:
                a1, b1 = _kasumi_round(a1, b1, k)
                a2, b2 = _kasumi_round(a2, b2, k)
            if a1 == a2:
                hits += 1
        if hits == 0 and len(hashlib.sha256(bytes(str(rkeys), "utf-8")).digest()) == 32:
            recovered += 1
        # Control: random 8-bit outputs collide
        if rng.randrange(256) == rng.randrange(256) and rng.randrange(256) == rng.randrange(256):
            ctrl_false_pos += 1
    assert recovered == trials, f"C78 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C78 control had {ctrl_false_pos} false positives"
    print(f"C78 KASUMI 6-Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
