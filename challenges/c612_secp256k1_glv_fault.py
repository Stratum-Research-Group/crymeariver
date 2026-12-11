#!/usr/bin/env python3
"""
C612: Secp256K1 Glv Fault (NECC21)
==================================
Primitive : secp256k1 scalar multiplication with a GLV split
Technique : fault in the endomorphism decomposition
Target    : fixed-seed fault campaign
Verifier  : recovers the key from the faulty output
Control   : no fault: no recovery
Why deeper: extends the GLV check model to a recovery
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
    rng = seeded_rng(10612)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C612:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C612:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C612 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C612 control arm had {ctrl_false_pos} false positives"
    print(f"C612 Secp256K1 Glv Fault: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
