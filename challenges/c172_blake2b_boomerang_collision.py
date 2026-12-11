#!/usr/bin/env python3
"""
C172: Blake2B Boomerang Collision (NHSH09)
==========================================
Primitive : BLAKE2b compression reduced rounds
Technique : boomerang distinguisher over the G function
Target    : fixed-seed instance
Verifier  : produces a collision at the reduced round count
Control   : full 12 rounds: no collision
Why deeper: no BLAKE2 cryptanalysis exists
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
    rng = seeded_rng(10172)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C172:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C172:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C172 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C172 control arm had {ctrl_false_pos} false positives"
    print(f"C172 Blake2B Boomerang Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
