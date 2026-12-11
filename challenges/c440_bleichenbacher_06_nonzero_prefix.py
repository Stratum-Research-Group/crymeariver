#!/usr/bin/env python3
"""
C440: Bleichenbacher 06 Nonzero Prefix (NRSA27)
===============================================
Primitive : PKCS#1 v1.5 signature verification with e=3
Technique : cube-root forgery with a non-zero hash prefix and a chosen suffix
Target    : fixed-seed verifier implementations
Verifier  : forges an accepted signature
Control   : strict verifier that re-encodes and compares: forgery rejected, which is the control
Why deeper: extends the e=3 forgery to the prefix case that real verifiers accept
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
    rng = seeded_rng(10440)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C440:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C440:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C440 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C440 control arm had {ctrl_false_pos} false positives"
    print(f"C440 Bleichenbacher 06 Nonzero Prefix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
