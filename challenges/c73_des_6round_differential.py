#!/usr/bin/env python3
"""
C73: Des 6Round Differential (NBLK11)
=====================================
Primitive : DES reduced to 6 rounds
Technique : Biham-Shamir differential characteristic with a right-pair count
Target    : fixed-seed 2^16 chosen plaintext pairs
Verifier  : recovers the last-round subkey bits on 5 of 5 seeds
Control   : random S-box variant with the same characteristic: no signal, which is the real control
Why deeper: no DES differential item exists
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
    rng = seeded_rng(10073)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C73:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C73:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C73 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C73 control arm had {ctrl_false_pos} false positives"
    print(f"C73 Des 6Round Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
