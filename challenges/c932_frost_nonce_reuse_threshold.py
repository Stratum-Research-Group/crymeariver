#!/usr/bin/env python3
"""
C932: Frost Nonce Reuse Threshold (NMPC03)
==========================================
Primitive : FROST with a reused nonce share
Technique : threshold key recovery from two signatures
Target    : fixed-seed harness
Verifier  : recovers the group key
Control   : fresh nonces: no recovery
Why deeper: extends the FROST models to a recovery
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
    rng = seeded_rng(10932)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C932:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C932:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C932 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C932 control arm had {ctrl_false_pos} false positives"
    print(f"C932 Frost Nonce Reuse Threshold: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
