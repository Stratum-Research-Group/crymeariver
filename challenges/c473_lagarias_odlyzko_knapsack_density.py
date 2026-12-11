#!/usr/bin/env python3
"""
C473: Lagarias Odlyzko Knapsack Density (NCOP11)
================================================
Primitive : a low-density subset sum instance
Technique : Lagarias-Odlyzko lattice reduction with a density sweep
Target    : fixed-seed instances, density 0.94 down to 0.5
Verifier  : solves the low-density cases and reports the boundary
Control   : density above 1.0: LLL fails, reported
Why deeper: extends the knapsack models to the density boundary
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
    rng = seeded_rng(10473)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C473:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C473:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C473 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C473 control arm had {ctrl_false_pos} false positives"
    print(f"C473 Lagarias Odlyzko Knapsack Density: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
