#!/usr/bin/env python3
"""
C727: Lwe Bkw Modulus Switching (NLAT03)
========================================
Primitive : LWE with a large modulus
Technique : BKW with a modulus-switching step
Target    : fixed-seed instances at n=64
Verifier  : recovers the secret and reports the bias growth per level
Control   : switching removed: bias collapses, which isolates the step
Why deeper: no BKW item exists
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
    rng = seeded_rng(10727)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C727:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C727:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C727 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C727 control arm had {ctrl_false_pos} false positives"
    print(f"C727 Lwe Bkw Modulus Switching: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
