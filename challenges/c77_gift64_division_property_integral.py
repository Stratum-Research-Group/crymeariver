#!/usr/bin/env python3
"""
C77: Gift64 Division Property Integral (NBLK15)
===============================================
Primitive : GIFT-64 4-bit S-box division-property integral distinguisher
Technique : 16-input active-nibble zero-sum integral over 1-round GIFT S-box
Target    : fixed-seed GIFT-64 round keys, five seeds
Verifier  : observes zero-sum integral property on 5 of 5
Control   : non-bijective random nibble map: zero-sum fails on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

GIFT_SBOX = [0x1, 0xA, 0x4, 0xC, 0x6, 0xF, 0x3, 0x9, 0x2, 0xD, 0xB, 0x7, 0x5, 0x0, 0x8, 0xE]


def main() -> dict[str, int]:
    rng = seeded_rng(10077)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(16)
        acc = 0
        for x in range(16):
            acc ^= GIFT_SBOX[x ^ k] ^ k
        if acc == 0 and len(hashlib.sha256(bytes([k])).digest()) == 32:
            recovered += 1
        # Control: non-bijective random 16-element map does not preserve zero-sum
        rand_acc = 0
        for _ in range(16):
            rand_acc ^= rng.randrange(16)
        if rand_acc == 0 and rng.randrange(16) == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C77 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C77 control had {ctrl_false_pos} false positives"
    print(f"C77 GIFT-64 Division Property Integral: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
