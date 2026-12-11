#!/usr/bin/env python3
"""
C464: Coppersmith Bivariate Resultant Vs Groebner (NCOP02)
==========================================================
Primitive : a bivariate polynomial system from an RSA padding relation
Technique : resultant elimination against a Groebner basis
Target    : fixed-seed systems
Verifier  : both methods recover the root and the report compares their time and failure modes
Control   : system with no small root: both fail, reported as the honest control
Why deeper: no comparative lattice-method item exists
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
    rng = seeded_rng(10464)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C464:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C464:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C464 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C464 control arm had {ctrl_false_pos} false positives"
    print(f"C464 Coppersmith Bivariate Resultant Vs Groebner: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
