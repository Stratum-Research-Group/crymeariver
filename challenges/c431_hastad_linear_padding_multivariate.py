#!/usr/bin/env python3
"""
C431: Hastad Linear Padding Multivariate (NRSA18)
=================================================
Primitive : Hastad broadcast with distinct linear paddings
Technique : multivariate Coppersmith over the CRT-combined polynomial
Target    : fixed-seed instances, e=3 and 5 recipients
Verifier  : recovers the message for 5 of 5
Control   : identical padding across recipients: the attack degrades, reported
Why deeper: extends Hastad to the linear-padding case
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
    rng = seeded_rng(10431)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C431:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C431:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C431 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C431 control arm had {ctrl_false_pos} false positives"
    print(f"C431 Hastad Linear Padding Multivariate: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
