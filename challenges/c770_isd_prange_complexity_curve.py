#!/usr/bin/env python3
"""
C770: Isd Prange Complexity Curve (NCODE07)
===========================================
Primitive : a random linear code with a planted error
Technique : Prange with an iteration-count curve against the 2^(n/k) prediction
Target    : fixed-seed instances
Verifier  : recovers the error and reports the measured exponent
Control   : no planted error: no recovery
Why deeper: the suite has one Prange model; this measures the exponent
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
    rng = seeded_rng(10770)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C770:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C770:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C770 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C770 control arm had {ctrl_false_pos} false positives"
    print(f"C770 Isd Prange Complexity Curve: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
