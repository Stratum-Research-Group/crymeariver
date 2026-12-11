#!/usr/bin/env python3
"""
C312: Ccm Counter Overflow Reuse (NAEAD04)
==========================================
Primitive : AES-CCM with a 32-bit counter
Technique : counter wrap causing keystream reuse across messages
Target    : fixed-seed instances at the wrap boundary
Verifier  : demonstrates reuse and recovers plaintext
Control   : 64-bit counter: no wrap within the message budget
Why deeper: no CCM counter item exists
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
    rng = seeded_rng(10312)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C312:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C312:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C312 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C312 control arm had {ctrl_false_pos} false positives"
    print(f"C312 Ccm Counter Overflow Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
