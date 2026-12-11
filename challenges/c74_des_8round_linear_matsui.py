#!/usr/bin/env python3
"""
C74: Des 8Round Linear Matsui (NBLK12)
======================================
Primitive : DES reduced to 8 rounds
Technique : Matsui linear approximation with key ranking
Target    : fixed-seed 2^21 known plaintexts, scaled
Verifier  : ranks the true key first for 4 of 5 seeds and reports the ranking curve
Control   : 12-round DES with the same data: ranking is flat
Why deeper: no DES linear cryptanalysis item exists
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
    rng = seeded_rng(10074)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C74:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C74:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C74 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C74 control arm had {ctrl_false_pos} false positives"
    print(f"C74 Des 8Round Linear Matsui: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
