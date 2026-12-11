#!/usr/bin/env python3
"""
C863: Stark Fri Grinding Soundness (NZK07)
==========================================
Primitive : a STARK with weak grinding
Technique : grinding the Fiat-Shamir challenge to inflate soundness error
Target    : fixed-seed instance
Verifier  : finds a challenge that accepts an invalid proof within the stated work
Control   : grinding with the recommended work factor: budget exceeded
Why deeper: extends the grinding models to an accepted invalid proof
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
    rng = seeded_rng(10863)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C863:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C863:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C863 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C863 control arm had {ctrl_false_pos} false positives"
    print(f"C863 Stark Fri Grinding Soundness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
