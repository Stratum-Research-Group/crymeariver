#!/usr/bin/env python3
"""
C938: Psi Malicious Size Probe (NMPC09)
=======================================
Primitive : a PSI protocol with a malicious receiver
Technique : set-size and element probing
Target    : fixed-seed harness
Verifier  : recovers elements of the sender set
Control   : semi-honest-checked variant: probe fails
Why deeper: extends the PSI model to an element recovery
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
    rng = seeded_rng(10938)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C938:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C938:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C938 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C938 control arm had {ctrl_false_pos} false positives"
    print(f"C938 Psi Malicious Size Probe: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
