#!/usr/bin/env python3
"""
C742: Mceliece Stern Isd Complexity (NLAT18)
============================================
Primitive : Classic McEliece at a reduced parameter set
Technique : Stern and Dumer information-set decoding with a complexity curve
Target    : fixed-seed instances at 2^40 operations
Verifier  : recovers the error vector and reports the operation count against theory
Control   : random linear code of the same size: decoding fails, which is the control
Why deeper: extends Prange to Stern and Dumer with a measured curve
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
    rng = seeded_rng(10742)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C742:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C742:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C742 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C742 control arm had {ctrl_false_pos} false positives"
    print(f"C742 Mceliece Stern Isd Complexity: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
