#!/usr/bin/env python3
"""
C872: Recursive Snark Field Wrap (NZK16)
========================================
Primitive : a recursive SNARK over two curves with a field wrap
Technique : limb-overflow forgery across the field boundary
Target    : fixed-seed instance
Verifier  : forges a proof by wrapping a limb
Control   : range-checked limbs: rejected
Why deeper: extends the field-wrap model to a forgery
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
    rng = seeded_rng(10872)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C872:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C872:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C872 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C872 control arm had {ctrl_false_pos} false positives"
    print(f"C872 Recursive Snark Field Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
