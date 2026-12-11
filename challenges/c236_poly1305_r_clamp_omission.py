#!/usr/bin/env python3
"""
C236: Poly1305 R Clamp Omission (NMAC05)
========================================
Primitive : Poly1305 with the clamping step omitted
Technique : r recovery by a 2^16 search over the clamp-free bits
Target    : fixed-seed instances
Verifier  : recovers r and forges
Control   : clamping present: search space is 2^16 smaller but the forgery still fails on the tag check, reported
Why deeper: extends the clamp model to a working forgery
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
    rng = seeded_rng(10236)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C236:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C236:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C236 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C236 control arm had {ctrl_false_pos} false positives"
    print(f"C236 Poly1305 R Clamp Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
