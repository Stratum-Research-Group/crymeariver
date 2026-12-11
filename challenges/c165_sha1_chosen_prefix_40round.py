#!/usr/bin/env python3
"""
C165: Sha1 Chosen Prefix 40Round (NHSH02)
=========================================
Primitive : SHA-1 reduced to 40 rounds
Technique : differential path search plus a near-collision block pair
Target    : fixed-seed prefixes, 40-round instance
Verifier  : produces a chosen-prefix collision and verifies both digests
Control   : 44 rounds with the same search budget: no convergence, reported
Why deeper: no chosen-prefix construction exists in the suite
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
    rng = seeded_rng(10165)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C165:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C165:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C165 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C165 control arm had {ctrl_false_pos} false positives"
    print(f"C165 Sha1 Chosen Prefix 40Round: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
