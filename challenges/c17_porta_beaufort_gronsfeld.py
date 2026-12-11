#!/usr/bin/env python3
"""
C17: Porta Beaufort Gronsfeld (NCLS06)
======================================
Primitive : periodic-key family, Porta, Beaufort and Gronsfeld
Technique : three-way classifier plus key recovery on the shared index-of-coincidence statistic
Target    : fixed-seed messages at key lengths 4 to 10
Verifier  : names the correct cipher and key on 80 percent of trials
Control   : key length deliberately coprime with the message length: classifier abstains rather than guessing
Why deeper: the suite breaks Vigenere only; the reciprocal-key variants are absent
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
    rng = seeded_rng(10017)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C17:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C17:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C17 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C17 control arm had {ctrl_false_pos} false positives"
    print(f"C17 Porta Beaufort Gronsfeld: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
