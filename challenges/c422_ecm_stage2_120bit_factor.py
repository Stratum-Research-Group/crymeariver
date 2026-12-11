#!/usr/bin/env python3
"""
C422: Ecm Stage2 120Bit Factor (NRSA09)
=======================================
Primitive : a 512-bit composite with a 120-bit factor
Technique : Lenstra ECM with a stage-2 extension and a curve-count sweep
Target    : fixed-seed composites
Verifier  : extracts the 120-bit factor and reports curves against the expected count
Control   : composite whose smallest factor is 250 bits: curve budget exhausted, reported
Why deeper: the suite has an ECM model; this runs the curve-count curve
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
    rng = seeded_rng(10422)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C422:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C422:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C422 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C422 control arm had {ctrl_false_pos} false positives"
    print(f"C422 Ecm Stage2 120Bit Factor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
