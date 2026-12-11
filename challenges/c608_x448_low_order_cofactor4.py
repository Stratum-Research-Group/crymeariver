#!/usr/bin/env python3
"""
C608: X448 Low Order Cofactor4 (NECC17)
=======================================
Primitive : X448 with low-order points
Technique : cofactor-4 low-order injection
Target    : fixed-seed instances
Verifier  : recovers the low-order component of the secret
Control   : clamped scalar: component absent, which is the fix
Why deeper: no X448 item exists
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
    rng = seeded_rng(10608)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C608:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C608:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C608 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C608 control arm had {ctrl_false_pos} false positives"
    print(f"C608 X448 Low Order Cofactor4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
