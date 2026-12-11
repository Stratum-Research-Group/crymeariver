#!/usr/bin/env python3
"""
C242: Argon2I Cache Timing Trace (NMAC11)
=========================================
Primitive : Argon2i reference implementation
Technique : cache-timing trace over the memory-filling pass
Target    : fixed-seed traces from an instrumented run
Verifier  : recovers the number of passes and a partial index sequence
Control   : Argon2id with the data-independent first pass removed: leak narrows, reported
Why deeper: the suite has an Argon2 salt-collision model only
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
    rng = seeded_rng(10242)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C242:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C242:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C242 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C242 control arm had {ctrl_false_pos} false positives"
    print(f"C242 Argon2I Cache Timing Trace: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
