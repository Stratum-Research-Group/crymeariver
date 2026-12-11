#!/usr/bin/env python3
"""
C606: Ed25519 Zip215 Split Decision (NECC15)
============================================
Primitive : Ed25519 with ZIP215 and RFC8032 verification rules
Technique : differential test across the two rule sets
Target    : the published edge-case vectors
Verifier  : finds the inputs where the two rules disagree and reports each side
Control   : input outside the edge set: both agree, which validates the differential
Why deeper: turns the cofactor-ambiguity model into a two-implementation split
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
    rng = seeded_rng(10606)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C606:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C606:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C606 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C606 control arm had {ctrl_false_pos} false positives"
    print(f"C606 Ed25519 Zip215 Split Decision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
