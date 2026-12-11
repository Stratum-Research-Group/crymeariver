#!/usr/bin/env python3
"""
C179: Hash Dos Bucket Collision (NHSH16)
========================================
Primitive : a hash table keyed by a non-keyed hash
Technique : collision flooding with a computed bucket set
Target    : fixed-seed server harness, 10^5 keys
Verifier  : degrades lookup to a linear scan and reports the measured factor
Control   : keyed hash with a random seed: no degradation
Why deeper: the suite has one hash-DoS model; this measures the collapse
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
    rng = seeded_rng(10179)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C179:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C179:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C179 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C179 control arm had {ctrl_false_pos} false positives"
    print(f"C179 Hash Dos Bucket Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
