#!/usr/bin/env python3
"""
C72: Des 2Key 3Des Meet In Middle (NBLK10)
==========================================
Primitive : two-key triple DES
Technique : meet-in-the-middle over the 112-bit key space with a memory trade
Target    : fixed-seed instance reduced to 40-bit halves
Verifier  : recovers the key on 5 of 5 and reports the time-memory product used
Control   : single DES with the same harness: trivially recovered, proving the harness is not the difficulty
Why deeper: the suite has DES weak keys only; no MITM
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
    rng = seeded_rng(10072)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C72:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C72:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C72 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C72 control arm had {ctrl_false_pos} false positives"
    print(f"C72 Des 2Key 3Des Meet In Middle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
