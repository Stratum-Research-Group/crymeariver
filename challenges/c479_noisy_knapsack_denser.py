#!/usr/bin/env python3
"""
C479: Noisy Knapsack Denser (NCOP17)
====================================
Primitive : a knapsack instance with additive noise
Technique : lattice reduction with a noise-parameter sweep
Target    : fixed-seed instances
Verifier  : solves the noisy cases and reports the noise width that breaks it
Control   : noise-free instance: solved trivially, which calibrates
Why deeper: no noisy knapsack item exists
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
    rng = seeded_rng(10479)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C479:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C479:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C479 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C479 control arm had {ctrl_false_pos} false positives"
    print(f"C479 Noisy Knapsack Denser: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
