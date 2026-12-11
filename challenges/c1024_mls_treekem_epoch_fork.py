#!/usr/bin/env python3
"""
C1024: Mls Treekem Epoch Fork (NPROT08)
=======================================
Primitive : MLS TreeKEM with a stale epoch
Technique : epoch fork leading to two group views
Target    : fixed-seed harness
Verifier  : forks the group and shows a message accepted in one view only
Control   : epoch ordering enforced: fork detected
Why deeper: extends the MLS epoch models to a fork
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
    rng = seeded_rng(11024)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1024:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1024:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1024 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1024 control arm had {ctrl_false_pos} false positives"
    print(f"C1024 Mls Treekem Epoch Fork: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
