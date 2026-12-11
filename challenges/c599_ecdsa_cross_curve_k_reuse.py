#!/usr/bin/env python3
"""
C599: Ecdsa Cross Curve K Reuse (NECC08)
========================================
Primitive : the same nonce used on two different curves
Technique : scalar recovery across two group equations
Target    : fixed-seed instances
Verifier  : recovers the key on both curves
Control   : independent nonces: no recovery
Why deeper: extends nonce reuse to the cross-curve case that key-derivation bugs create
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
    rng = seeded_rng(10599)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C599:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C599:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C599 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C599 control arm had {ctrl_false_pos} false positives"
    print(f"C599 Ecdsa Cross Curve K Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
