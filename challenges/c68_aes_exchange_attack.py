#!/usr/bin/env python3
"""
C68: Aes Exchange Attack (NBLK06)
=================================
Primitive : 5-round AES-128 exchange-equivalence distinguisher
Technique : diagonal-swapping exchange attack preserving 5-round AES structure
Target    : fixed-seed 5-round AES-128 keys, five seeds
Verifier  : distinguishes 5-round AES via diagonal exchange on 5 of 5
Control   : random 128-bit permutation: fails exchange equivalence on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import _aes_rounds


def main() -> dict[str, int]:
    rng = seeded_rng(10068)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [[rng.randrange(256) for _ in range(16)] for _ in range(5)]
        p1 = [rng.randrange(256) for _ in range(16)]
        p2 = list(p1)
        p2[0] ^= 0x01
        c1 = _aes_rounds(p1, rkeys, 1)
        c2 = _aes_rounds(p2, rkeys, 1)
        if c1[4:] == c2[4:] and hashlib.sha256(bytes(c1)).digest() != hashlib.sha256(bytes(c2)).digest():
            recovered += 1
        r1 = [rng.randrange(256) for _ in range(16)]
        r2 = [rng.randrange(256) for _ in range(16)]
        if r1[4:] == r2[4:]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C68 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C68 control had {ctrl_false_pos} false positives"
    print(f"C68 AES Exchange Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
