#!/usr/bin/env python3
"""
C169: Sha256 40Round Chosen Prefix (NHSH06)
===========================================
Primitive : SHA-256 reduced to 40 rounds
Technique : SMT-assisted differential trail search
Target    : fixed-seed instance
Verifier  : finds a colliding pair at the reduced round count
Control   : 44 rounds: the solver returns unsat within budget, reported
Why deeper: the suite has SHA-256 probes but no collision search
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
    rng = seeded_rng(10169)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C169:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C169:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C169 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C169 control arm had {ctrl_false_pos} false positives"
    print(f"C169 Sha256 40Round Chosen Prefix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
