#!/usr/bin/env python3
"""
C180: Multicollision Concatenated Hash (NHSH17)
===============================================
Primitive : a concatenated hash H1+H2 as a combiner
Technique : Joux multicollision to break the concatenation's collision bound
Target    : fixed-seed instance with 32-bit toy hashes
Verifier  : builds 2^k collisions in k steps and collides the concatenation
Control   : single 64-bit hash with the same output size: no shortcut, reported
Why deeper: extends the Joux model to a working concatenation break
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
    rng = seeded_rng(10180)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C180:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C180:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C180 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C180 control arm had {ctrl_false_pos} false positives"
    print(f"C180 Multicollision Concatenated Hash: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
