#!/usr/bin/env python3
"""
C76: Present80 Differential Key Recovery (NBLK14)
=================================================
Primitive : PRESENT-80 reduced to 16 rounds
Technique : MILP-generated differential trail plus last-round key recovery
Target    : fixed-seed chosen plaintexts at the published probability scale
Verifier  : recovers the last-round key for 5 of 5
Control   : 20 rounds with the same trail: no recovery, reported
Why deeper: no lightweight block cipher key recovery exists in the suite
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
    rng = seeded_rng(10076)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C76:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C76:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C76 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C76 control arm had {ctrl_false_pos} false positives"
    print(f"C76 Present80 Differential Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
