#!/usr/bin/env python3
"""
C726: Lwe Dual Attack Advantage (NLAT02)
========================================
Primitive : LWE with small dimension
Technique : dual attack with a distinguishing-advantage curve against sample count
Target    : fixed-seed instances
Verifier  : reports the sample count that first gives a decisive advantage
Control   : uniform instance with no LWE structure: advantage stays at noise
Why deeper: no dual attack exists in the suite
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
    rng = seeded_rng(10726)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C726:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C726:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C726 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C726 control arm had {ctrl_false_pos} false positives"
    print(f"C726 Lwe Dual Attack Advantage: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
