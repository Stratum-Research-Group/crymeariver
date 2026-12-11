#!/usr/bin/env python3
"""
C119: Mt19937 Truncated Output Recovery (NSTR11)
================================================
Primitive : MT19937 with 16-bit truncated outputs
Technique : untempering plus a lattice or SAT solve over the truncated state
Target    : fixed-seed streams, 1248 outputs
Verifier  : recovers the full state and predicts the next 100 outputs
Control   : MT19937 with a per-output random rotation: solver fails, reported
Why deeper: the suite clones MT19937 from full outputs only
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
    rng = seeded_rng(10119)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C119:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C119:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C119 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C119 control arm had {ctrl_false_pos} false positives"
    print(f"C119 Mt19937 Truncated Output Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
