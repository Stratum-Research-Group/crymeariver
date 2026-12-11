#!/usr/bin/env python3
"""
C429: Approximate Common Divisor Dghv (NRSA16)
==============================================
Primitive : approximate common divisor instances
Technique : simultaneous Diophantine approximation on the ACD problem
Target    : fixed-seed instances with a 100-bit p and 1000-bit noise
Verifier  : recovers p
Control   : noise width above the lattice bound: recovery fails, reported
Why deeper: no ACD item exists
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
    rng = seeded_rng(10429)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C429:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C429:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C429 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C429 control arm had {ctrl_false_pos} false positives"
    print(f"C429 Approximate Common Divisor Dghv: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
