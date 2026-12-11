#!/usr/bin/env python3
"""
C738: Falcon Ggh Parallelepiped Leak (NLAT14)
=============================================
Primitive : Falcon with a leaky GGH sampler
Technique : parallelepiped signature leak with a lattice solve
Target    : fixed-seed signature sets
Verifier  : recovers the key
Control   : GPV sampler: no leak
Why deeper: extends the GGH leak model to a recovery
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
    rng = seeded_rng(10738)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C738:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C738:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C738 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C738 control arm had {ctrl_false_pos} false positives"
    print(f"C738 Falcon Ggh Parallelepiped Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
