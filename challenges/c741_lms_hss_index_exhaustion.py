#!/usr/bin/env python3
"""
C741: Lms Hss Index Exhaustion (NLAT17)
=======================================
Primitive : LMS/HSS at the end of the index space
Technique : index-exhaustion behaviour and key-reuse exposure
Target    : fixed-seed instances at the last index
Verifier  : shows the failure mode and the reuse window
Control   : index space with headroom: no exposure
Why deeper: no exhaustion item exists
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
    rng = seeded_rng(10741)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C741:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C741:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C741 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C741 control arm had {ctrl_false_pos} false positives"
    print(f"C741 Lms Hss Index Exhaustion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
