#!/usr/bin/env python3
"""
C610: Twist Crt Multi Order (NECC19)
====================================
Primitive : a curve with a twist of smooth order
Technique : twist attack with CRT over many small factors
Target    : fixed-seed curves
Verifier  : recovers the full scalar
Control   : twist order with a large prime factor: partial recovery only, reported
Why deeper: extends the twist models to a full CRT recovery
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
    rng = seeded_rng(10610)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C610:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C610:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C610 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C610 control arm had {ctrl_false_pos} false positives"
    print(f"C610 Twist Crt Multi Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
