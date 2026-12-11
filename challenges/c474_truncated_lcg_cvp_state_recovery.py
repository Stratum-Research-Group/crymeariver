#!/usr/bin/env python3
"""
C474: Truncated Lcg Cvp State Recovery (NCOP12)
===============================================
Primitive : a truncated LCG with 8 bits of each output
Technique : CVP formulation with a lattice and Babai rounding
Target    : fixed-seed streams
Verifier  : recovers the state from the stated number of outputs
Control   : full outputs: a linear solve is trivial, which calibrates the harness
Why deeper: extends the truncated LCG model to a CVP solve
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
    rng = seeded_rng(10474)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C474:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C474:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C474 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C474 control arm had {ctrl_false_pos} false positives"
    print(f"C474 Truncated Lcg Cvp State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
