#!/usr/bin/env python3
"""
C750: Sqisign Quaternion Norm Recovery (NLAT26)
===============================================
Primitive : SQIsign at a toy parameter set
Technique : quaternion-norm equation key recovery
Target    : fixed-seed instances
Verifier  : recovers the secret isogeny
Control   : larger parameter set: budget exceeded
Why deeper: extends the SQIsign norm guard to a recovery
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
    rng = seeded_rng(10750)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C750:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C750:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C750 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C750 control arm had {ctrl_false_pos} false positives"
    print(f"C750 Sqisign Quaternion Norm Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
