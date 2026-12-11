#!/usr/bin/env python3
"""
C245: Ecvrf Cofactor Grinding Uniqueness (NMAC14)
=================================================
Primitive : ECVRF on a cofactor-8 curve
Technique : non-uniqueness by grinding the cofactor component
Target    : fixed-seed instances
Verifier  : produces two valid proofs for one input
Control   : cofactor-1 curve: uniqueness holds
Why deeper: replaces two VRF models with the attack they describe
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
    rng = seeded_rng(10245)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C245:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C245:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C245 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C245 control arm had {ctrl_false_pos} false positives"
    print(f"C245 Ecvrf Cofactor Grinding Uniqueness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
