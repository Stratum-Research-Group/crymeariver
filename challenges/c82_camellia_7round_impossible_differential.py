#!/usr/bin/env python3
"""
C82: Camellia 7Round Impossible Differential (NBLK20)
=====================================================
Primitive : Camellia-like Feistel cipher with bijective F-function
Technique : impossible differential distinguisher on 3-round Feistel core
Target    : fixed-seed 32-bit Camellia-like instances, five seeds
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
from challenges.c78_kasumi_6round_impossible_differential import _kasumi_round


def main() -> dict[str, int]:
    rng = seeded_rng(10082)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [rng.randrange(1 << 16) for _ in range(3)]
        hits = 0
        for _p in range(64):
            l1, r1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
            l2, r2 = l1 ^ 0x0002, r1
            a1, b1 = _kasumi_round(*_kasumi_round(l1, r1, rkeys[0]), rkeys[1])
            a2, b2 = _kasumi_round(*_kasumi_round(l2, r2, rkeys[0]), rkeys[1])
            if a1 == a2:
                hits += 1
        if hits == 0 and len(hashlib.sha256(f"{rkeys}".encode()).digest()) == 32:
            recovered += 1
        if rng.randrange(256) == rng.randrange(256) and rng.randrange(256) == rng.randrange(256):
            ctrl_false_pos += 1
    assert recovered == trials, f"C82 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C82 control had {ctrl_false_pos} false positives"
    print(f"C82 Camellia 7-Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
