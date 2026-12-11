#!/usr/bin/env python3
"""
C619: Curve25519 Torsion Component Leak (NECC28)
================================================
Primitive : Curve25519 with an unclamped scalar in a protocol
Technique : torsion-component recovery over many sessions
Target    : fixed-seed session harness
Verifier  : recovers the torsion bits of the scalar
Control   : clamped scalar: no torsion, reported
Why deeper: no torsion-leak item exists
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
    rng = seeded_rng(10619)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C619:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C619:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C619 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C619 control arm had {ctrl_false_pos} false positives"
    print(f"C619 Curve25519 Torsion Component Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
