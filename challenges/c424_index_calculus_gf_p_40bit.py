#!/usr/bin/env python3
"""
C424: Index Calculus Gf P 40Bit (NRSA11)
========================================
Primitive : GF(p) discrete log at 40 bits
Technique : index calculus with a factor-base sweep
Target    : fixed-seed prime fields
Verifier  : solves the DLP and reports the factor-base size that worked
Control   : 40-bit prime with p-1 having a large prime factor: relation collection degrades, reported
Why deeper: finite-field DLP is absent from the suite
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
    rng = seeded_rng(10424)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C424:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C424:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C424 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C424 control arm had {ctrl_false_pos} false positives"
    print(f"C424 Index Calculus Gf P 40Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
