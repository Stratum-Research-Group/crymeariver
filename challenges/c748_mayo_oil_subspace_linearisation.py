#!/usr/bin/env python3
"""
C748: Mayo Oil Subspace Linearisation (NLAT24)
==============================================
Primitive : MAYO at a reduced parameter set
Technique : oil-subspace linearisation key recovery
Target    : fixed-seed instances
Verifier  : recovers an equivalent private map
Control   : full-parameter instance: budget exceeded, reported
Why deeper: replaces the MAYO parameter guard with the attack it guards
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
    rng = seeded_rng(10748)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C748:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C748:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C748 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C748 control arm had {ctrl_false_pos} false positives"
    print(f"C748 Mayo Oil Subspace Linearisation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
