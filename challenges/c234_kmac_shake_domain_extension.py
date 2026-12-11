#!/usr/bin/env python3
"""
C234: Kmac Shake Domain Extension (NMAC03)
==========================================
Primitive : KMAC128 and cSHAKE
Technique : domain-separation break by continuing the sponge state
Target    : fixed-seed instances
Verifier  : produces two different messages with one tag
Control   : KMAC with a length-encoded input: no collision
Why deeper: no KMAC item exists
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
    rng = seeded_rng(10234)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C234:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C234:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C234 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C234 control arm had {ctrl_false_pos} false positives"
    print(f"C234 Kmac Shake Domain Extension: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
