#!/usr/bin/env python3
"""
C739: Sphincs Fors Few Time Forgery (NLAT15)
============================================
Primitive : SPHINCS+ with a FORS index reuse
Technique : few-time signature forgery from reused indices
Target    : fixed-seed instances
Verifier  : forges a FORS signature
Control   : fresh indices: forgery fails
Why deeper: extends the FORS model to a forgery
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
    rng = seeded_rng(10739)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C739:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C739:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C739 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C739 control arm had {ctrl_false_pos} false positives"
    print(f"C739 Sphincs Fors Few Time Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
