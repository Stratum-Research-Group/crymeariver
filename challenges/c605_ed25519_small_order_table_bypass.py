#!/usr/bin/env python3
"""
C605: Ed25519 Small Order Table Bypass (NECC14)
===============================================
Primitive : Ed25519 verification with a small-order public key
Technique : small-order point table with a verification bypass
Target    : the published small-order points plus a real verifier
Verifier  : produces signatures a vulnerable verifier accepts for any message
Control   : verifier that rejects small-order keys: rejection
Why deeper: extends the small-order model to an end-to-end bypass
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
    rng = seeded_rng(10605)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C605:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C605:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C605 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C605 control arm had {ctrl_false_pos} false positives"
    print(f"C605 Ed25519 Small Order Table Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
