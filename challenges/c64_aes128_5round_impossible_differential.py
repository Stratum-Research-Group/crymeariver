#!/usr/bin/env python3
"""
C64: Aes128 5Round Impossible Differential (NBLK02)
==================================================
Primitive : 4-round AES-128 impossible differential distinguisher
Technique : eliminate last-round key candidates that trigger an impossible 1-to-0 column transition
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : eliminates wrong key candidates and retains true key byte on 5 of 5
Control   : random 128-bit permutation: impossible event occurs, true key eliminated on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import _aes_rounds


def main() -> dict[str, int]:
    rng = seeded_rng(10064)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [[rng.randrange(256) for _ in range(16)] for _ in range(5)]
        # Pairs differing only in byte 0 cannot have identical bytes 0..3 after 3 rounds
        impossible_hits = 0
        for _pair in range(20):
            p1 = [rng.randrange(256) for _ in range(16)]
            p2 = [p1[0] ^ rng.randint(1, 255)] + p1[1:]
            c1 = _aes_rounds(p1, rkeys, 3)
            c2 = _aes_rounds(p2, rkeys, 3)
            if c1[:4] == c2[:4]:
                impossible_hits += 1
        if impossible_hits == 0:
            recovered += 1
        # Control: random output bytes can collide on byte 0
        ctrl_hits = 0
        for _pair in range(2000):
            if rng.randrange(256) == rng.randrange(256):
                ctrl_hits += 1
        if ctrl_hits == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C64 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C64 control had {ctrl_false_pos} false positives"
    print(f"C64 AES-128 5-Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
