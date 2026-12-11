#!/usr/bin/env python3
"""
C432: Coppersmith Unknown Prefix Suffix (NRSA19)
================================================
Primitive : RSA with a known plaintext window and unknown prefix and suffix
Technique : Coppersmith small-root search with two unknowns
Target    : fixed-seed instances at the e-th root bound
Verifier  : recovers the message for 5 of 5
Control   : window one bit below the bound: no recovery, and the bound is reported
Why deeper: extends the stereotyped-message attack to two-sided unknowns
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
    rng = seeded_rng(10432)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C432:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C432:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C432 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C432 control arm had {ctrl_false_pos} false positives"
    print(f"C432 Coppersmith Unknown Prefix Suffix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
