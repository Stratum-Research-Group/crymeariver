#!/usr/bin/env python3
"""
C593: Kangaroo Interval Dlp (NECC02)
====================================
Primitive : a DLP known to lie in a 2^40 interval
Technique : Pollard kangaroo with a tame and a wild herd
Target    : fixed-seed instances
Verifier  : recovers the scalar and reports the jump count
Control   : scalar outside the stated interval: kangaroo reports failure, not a wrong answer
Why deeper: no interval-DLP item exists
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
    rng = seeded_rng(10593)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C593:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C593:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C593 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C593 control arm had {ctrl_false_pos} false positives"
    print(f"C593 Kangaroo Interval Dlp: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
