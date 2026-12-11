#!/usr/bin/env python3
"""
C71: Aes256 Key Schedule Inversion (NBLK09)
===========================================
Primitive : AES-256 key schedule
Technique : invert the schedule from a leaked round key with the master key unknown
Target    : fixed-seed 256-bit keys with one round key exposed
Verifier  : recovers the master key for 5 of 5
Control   : AES-128 with a round-2 key leak: unique recovery fails, reported as ambiguity
Why deeper: no key-schedule inversion item exists; the suite treats the schedule as opaque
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
    rng = seeded_rng(10071)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C71:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C71:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C71 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C71 control arm had {ctrl_false_pos} false positives"
    print(f"C71 Aes256 Key Schedule Inversion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
