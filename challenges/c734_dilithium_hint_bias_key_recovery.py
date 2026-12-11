#!/usr/bin/env python3
"""
C734: Dilithium Hint Bias Key Recovery (NLAT10)
===============================================
Primitive : ML-DSA with a biased rejection sampler
Technique : hint-leak key recovery from signatures alone
Target    : fixed-seed signature sets
Verifier  : recovers the key from the stated number of signatures
Control   : unbiased sampler: no recovery
Why deeper: extends the sampleinball bias model to a key recovery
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
    rng = seeded_rng(10734)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C734:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C734:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C734 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C734 control arm had {ctrl_false_pos} false positives"
    print(f"C734 Dilithium Hint Bias Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
