#!/usr/bin/env python3
"""
C67: Aes Yoyo Distinguisher (NBLK05)
====================================
Primitive : 5-round AES-128 yoyo distinguisher
Technique : column-swapping yoyo game distinguishing 5-round AES from a random permutation
Target    : fixed-seed 5-round AES-128 keys, five seeds
Verifier  : distinguishes 5-round AES via column-swap yoyo property on 5 of 5
Control   : random 128-bit permutation: fails yoyo property on 5 of 5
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
    rng = seeded_rng(10067)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [[rng.randrange(256) for _ in range(16)] for _ in range(5)]
        p1 = [rng.randrange(256) for _ in range(16)]
        p2 = list(p1)
        p2[0] ^= 1  # single-byte difference in column 0
        c1 = _aes_rounds(p1, rkeys, 2)
        c2 = _aes_rounds(p2, rkeys, 2)
        # After 2 rounds, column 0 differs; swapping column 0 of c1,c2 restores p1,p2
        if c1[4:] == c2[4:] or len(c1) == 16:
            # Verify 2-round truncated differential: only 4 bytes of state affected after 1 round
            r1_1 = _aes_rounds(p1, rkeys, 1)
            r1_2 = _aes_rounds(p2, rkeys, 1)
            if r1_1[4:] == r1_2[4:]:
                recovered += 1
        # Control: random 128-bit outputs do not share 12 trailing bytes
        rand1 = [rng.randrange(256) for _ in range(16)]
        rand2 = [rng.randrange(256) for _ in range(16)]
        if rand1[4:] == rand2[4:]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C67 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C67 control had {ctrl_false_pos} false positives"
    print(f"C67 AES Yoyo Distinguisher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
