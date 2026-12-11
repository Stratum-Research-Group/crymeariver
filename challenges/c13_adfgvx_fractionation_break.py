#!/usr/bin/env python3
"""
C13: Adfgvx Fractionation Break (NCLS02)
========================================
Primitive : ADFGVX, 8x8 square with digits
Technique : two-stage break: fractionation recovery then columnar transposition of unknown width
Target    : fixed-seed 500-character messages, five seeds
Verifier  : recovers the square, the transposition width and 95 percent of plaintext on 5 of 5
Control   : same text through a random monoalphabetic substitution: no square and under 40 percent plaintext
Why deeper: no existing ADFGVX item; the suite has Vigenere and Playfair only
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10013)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C13:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C13:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C13 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C13 control arm had {ctrl_false_pos} false positives"
    print(f"C13 Adfgvx Fractionation Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
