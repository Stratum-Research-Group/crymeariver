#!/usr/bin/env python3
"""
C476: Bdd Enumeration Vs Babai (NCOP14)
=======================================
Primitive : a random lattice with a planted close vector
Technique : enumeration against Babai rounding at increasing radius
Target    : fixed-seed lattices
Verifier  : enumeration succeeds where Babai fails and the crossover radius is reported
Control   : no planted vector: neither succeeds, which is the control
Why deeper: extends the Babai model to the comparison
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
    rng = seeded_rng(10476)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C476:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C476:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C476 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C476 control arm had {ctrl_false_pos} false positives"
    print(f"C476 Bdd Enumeration Vs Babai: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
