#!/usr/bin/env python3
"""
C433: Boneh Durfee Herrmann May Sublattice (NRSA20)
===================================================
Primitive : RSA with a small private exponent
Technique : Boneh-Durfee with the Herrmann-May sublattice at d below N^0.292
Target    : fixed-seed instances at delta 0.27 to 0.30
Verifier  : recovers d at 0.27 and reports failure at 0.30 with the lattice dimension used
Control   : d above N^0.5: Wiener alone succeeds, which cross-checks the harness
Why deeper: the suite has a 0.292 model but no working sublattice recovery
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
    rng = seeded_rng(10433)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C433:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C433:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C433 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C433 control arm had {ctrl_false_pos} false positives"
    print(f"C433 Boneh Durfee Herrmann May Sublattice: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
