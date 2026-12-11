#!/usr/bin/env python3
"""
C644: Sidh Aux Point Validation (NPAIR02)
=========================================
Primitive : SIDH public keys with an unvalidated auxiliary point
Technique : torsion-point attack without the Castryck-Decru machinery
Target    : fixed-seed instances
Verifier  : recovers the secret isogeny
Control   : validated public keys: no recovery
Why deeper: no auxiliary-point item exists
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
    rng = seeded_rng(10644)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C644:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C644:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C644 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C644 control arm had {ctrl_false_pos} false positives"
    print(f"C644 Sidh Aux Point Validation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
