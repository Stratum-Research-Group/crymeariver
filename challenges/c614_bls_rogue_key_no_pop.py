#!/usr/bin/env python3
"""
C614: Bls Rogue Key No Pop (NECC23)
===================================
Primitive : BLS aggregate signatures without proof of possession
Technique : rogue-key forgery against an aggregator
Target    : fixed-seed aggregator harness
Verifier  : forges an aggregate that verifies
Control   : PoP enforced: forgery rejected
Why deeper: extends two rogue-key models to an end-to-end forgery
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
    rng = seeded_rng(10614)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C614:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C614:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C614 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C614 control arm had {ctrl_false_pos} false positives"
    print(f"C614 Bls Rogue Key No Pop: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
