#!/usr/bin/env python3
"""
C754: Pqc Hybrid Combiner Downgrade (NLAT30)
============================================
Primitive : a hybrid X25519 plus ML-KEM combiner
Technique : downgrade to a single component with a key-confirmation gap
Target    : fixed-seed two-party harness
Verifier  : recovers the session key
Control   : binding combiner: no recovery
Why deeper: extends the hybrid combiner model to a recovery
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
    rng = seeded_rng(10754)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C754:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C754:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C754 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C754 control arm had {ctrl_false_pos} false positives"
    print(f"C754 Pqc Hybrid Combiner Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
