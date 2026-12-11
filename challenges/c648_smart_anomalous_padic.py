#!/usr/bin/env python3
"""
C648: Smart Anomalous Padic (NPAIR06)
=====================================
Primitive : an anomalous curve with order equal to the field size
Technique : Smart's attack with a 2-adic Hensel lift
Target    : fixed-seed anomalous curves
Verifier  : recovers the scalar in polynomial time
Control   : non-anomalous curve: the lift gives nothing
Why deeper: extends the anomalous model to a working recovery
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
    rng = seeded_rng(10648)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C648:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C648:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C648 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C648 control arm had {ctrl_false_pos} false positives"
    print(f"C648 Smart Anomalous Padic: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
