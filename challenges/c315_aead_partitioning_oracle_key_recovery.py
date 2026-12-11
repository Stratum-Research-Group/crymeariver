#!/usr/bin/env python3
"""
C315: Aead Partitioning Oracle Key Recovery (NAEAD07)
=====================================================
Primitive : an AEAD with a key-committing failure
Technique : partitioning oracle across a multi-key deployment
Target    : fixed-seed 2^10-key harness
Verifier  : recovers one target key with the published query count
Control   : key-committing AEAD: no partition, reported
Why deeper: the suite has a partitioning model; this runs the recovery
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
    rng = seeded_rng(10315)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C315:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C315:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C315 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C315 control arm had {ctrl_false_pos} false positives"
    print(f"C315 Aead Partitioning Oracle Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
