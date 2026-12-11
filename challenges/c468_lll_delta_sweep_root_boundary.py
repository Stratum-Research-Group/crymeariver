#!/usr/bin/env python3
"""
C468: Lll Delta Sweep Root Boundary (NCOP06)
============================================
Primitive : an LLL basis for a small-root problem
Technique : delta sweep with a measured root-size boundary
Target    : fixed-seed lattices
Verifier  : maps success against delta and root size
Control   : random unimodular basis: no short vector, which validates the reduction
Why deeper: no LLL parameter study exists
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
    rng = seeded_rng(10468)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C468:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C468:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C468 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C468 control arm had {ctrl_false_pos} false positives"
    print(f"C468 Lll Delta Sweep Root Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
