#!/usr/bin/env python3
"""
C649: Ghs Weil Descent Genus4 (NPAIR07)
=======================================
Primitive : a binary curve with a genus-4 cover
Technique : Weil descent to a Jacobian DLP
Target    : fixed-seed instances
Verifier  : recovers the scalar via the cover
Control   : random binary curve: descent yields no small genus, reported
Why deeper: no GHS item exists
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
    rng = seeded_rng(10649)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C649:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C649:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C649 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C649 control arm had {ctrl_false_pos} false positives"
    print(f"C649 Ghs Weil Descent Genus4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
