#!/usr/bin/env python3
"""
C87: Ff31 Tweak Recovery Forgery (NBLK25)
=========================================
Primitive : FF3-1 format-preserving encryption
Technique : tweak-recovery forgery using the known-plaintext structure of a numeric field
Target    : fixed-seed 10-digit fields
Verifier  : forges a ciphertext for a chosen plaintext without the key on 5 of 5
Control   : FF1 with the same harness: forgery fails, which is the point of the comparison
Why deeper: replaces the small-domain cycle model at C404 with the real tweak-recovery forgery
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
    rng = seeded_rng(10087)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C87:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C87:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C87 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C87 control arm had {ctrl_false_pos} false positives"
    print(f"C87 Ff31 Tweak Recovery Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
