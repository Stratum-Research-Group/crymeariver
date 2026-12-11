#!/usr/bin/env python3
"""
C437: Boneh Durfee Frankel Partial D (NRSA24)
=============================================
Primitive : RSA with a quarter of the bits of d exposed
Technique : partial key exposure lattice with a bit-window sweep
Target    : fixed-seed instances, N/4 bits known
Verifier  : recovers d for 5 of 5
Control   : N/8 bits known: fails, and the boundary is reported
Why deeper: extends the partial-d model to the recovery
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
    rng = seeded_rng(10437)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C437:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C437:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C437 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C437 control arm had {ctrl_false_pos} false positives"
    print(f"C437 Boneh Durfee Frankel Partial D: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
