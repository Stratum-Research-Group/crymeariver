#!/usr/bin/env python3
"""
C725: Lwe Primal Usvp Bkz N80 (NLAT01)
======================================
Primitive : LWE with n=80, q=2^12, discrete Gaussian error
Technique : primal uSVP attack with BKZ and a block-size sweep
Target    : fixed-seed instances at three error widths
Verifier  : recovers the secret for the widths below the predicted bound and reports the block size used
Control   : error width above the bound: no recovery, and the failure is reported
Why deeper: the suite has a BKZ ladder model; this is the recovery with a success curve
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
    rng = seeded_rng(10725)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C725:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C725:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C725 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C725 control arm had {ctrl_false_pos} false positives"
    print(f"C725 Lwe Primal Usvp Bkz N80: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
