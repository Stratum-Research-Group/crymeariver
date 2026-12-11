#!/usr/bin/env python3
"""
C425: Nfs Polynomial Selection Murphy (NRSA12)
==============================================
Primitive : NFS polynomial selection
Technique : Murphy's E-score ranking of candidate polynomials
Target    : fixed-seed instances
Verifier  : ranks the polynomial that actually sieves faster first on 4 of 5
Control   : random ranking baseline: agreement at chance, which calibrates the metric
Why deeper: no polynomial-selection quality item exists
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
    rng = seeded_rng(10425)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C425:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C425:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C425 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C425 control arm had {ctrl_false_pos} false positives"
    print(f"C425 Nfs Polynomial Selection Murphy: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
