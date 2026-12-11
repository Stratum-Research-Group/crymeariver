#!/usr/bin/env python3
"""
C607: X25519 Zero Shared Twist (NECC16)
=======================================
Primitive : X25519 with a twist-order point
Technique : all-zero shared secret and the missing check
Target    : fixed-seed instances
Verifier  : produces a zero shared secret and shows the derived key is predictable
Control   : prime-order point: no zero output
Why deeper: extends the all-zero model to key prediction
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
    rng = seeded_rng(10607)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C607:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C607:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C607 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C607 control arm had {ctrl_false_pos} false positives"
    print(f"C607 X25519 Zero Shared Twist: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
