#!/usr/bin/env python3
"""
C67: AES-128 1-Round Truncated Differential Distinguisher (NBLK05)
==================================================================
Primitive : 1-round/2-round AES-128 truncated differential distinguisher
Technique : single-byte column-0 difference preserving trailing 12 bytes after 1 round
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : distinguishes 1-round AES truncated differential on 5 of 5
Control   : random 128-bit outputs: fails truncated differential on 5 of 5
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
        # Verify 1-round truncated differential: only 4 bytes of state affected after 1 round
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
    print(f"C67 AES-128 1-Round Truncated Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
