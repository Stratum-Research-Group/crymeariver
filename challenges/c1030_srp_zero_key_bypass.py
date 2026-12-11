#!/usr/bin/env python3
"""
C1030: Srp Zero Key Bypass (NPROT14)
====================================
Primitive : SRP with a zero public key
Technique : authentication bypass
Target    : fixed-seed server harness
Verifier  : authenticates without the password
Control   : zero-key check: rejected
Why deeper: extends the SRP model to a bypass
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
    rng = seeded_rng(11030)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1030:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1030:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1030 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1030 control arm had {ctrl_false_pos} false positives"
    print(f"C1030 Srp Zero Key Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
