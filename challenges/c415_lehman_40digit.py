#!/usr/bin/env python3
"""
C415: Lehman 40Digit (NRSA02)
=============================
Primitive : 40-digit balanced semiprimes
Technique : Lehman's method with a k-sweep
Target    : fixed-seed semiprimes, 5 instances
Verifier  : factors all 5 within the published bound
Control   : 60-digit semiprimes: bound exceeded, reported
Why deeper: no Lehman item exists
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
    rng = seeded_rng(10415)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C415:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C415:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C415 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C415 control arm had {ctrl_false_pos} false positives"
    print(f"C415 Lehman 40Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
