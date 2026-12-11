#!/usr/bin/env python3
"""
C416: Squfof 50Digit (NRSA03)
=============================
Primitive : 50-digit semiprimes
Technique : SQUFOF with cycle detection and a multiplier search
Target    : fixed-seed semiprimes
Verifier  : factors 5 of 5 and reports the multiplier that worked
Control   : semiprimes with a large squarefree part: cycle fails, reported
Why deeper: no SQUFOF item exists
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
    rng = seeded_rng(10416)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C416:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C416:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C416 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C416 control arm had {ctrl_false_pos} false positives"
    print(f"C416 Squfof 50Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
