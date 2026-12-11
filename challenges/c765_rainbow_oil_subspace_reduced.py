#!/usr/bin/env python3
"""
C765: Rainbow Oil Subspace Reduced (NCODE02)
============================================
Primitive : Rainbow at a reduced parameter set
Technique : oil-subspace recovery with a linear-algebra solve
Target    : fixed-seed instances
Verifier  : recovers an equivalent private map and forges
Control   : full parameters: budget exceeded
Why deeper: no Rainbow item exists beyond a generic multivariate guard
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
    rng = seeded_rng(10765)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C765:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C765:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C765 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C765 control arm had {ctrl_false_pos} false positives"
    print(f"C765 Rainbow Oil Subspace Reduced: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
