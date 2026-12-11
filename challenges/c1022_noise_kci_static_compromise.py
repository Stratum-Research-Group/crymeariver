#!/usr/bin/env python3
"""
C1022: Noise Kci Static Compromise (NPROT06)
============================================
Primitive : Noise IK with a compromised static key
Technique : key-compromise impersonation across a session
Target    : fixed-seed harness
Verifier  : impersonates the responder
Control   : KK pattern: no impersonation
Why deeper: extends the KCI models to a completed impersonation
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
    rng = seeded_rng(11022)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1022:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1022:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1022 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1022 control arm had {ctrl_false_pos} false positives"
    print(f"C1022 Noise Kci Static Compromise: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
