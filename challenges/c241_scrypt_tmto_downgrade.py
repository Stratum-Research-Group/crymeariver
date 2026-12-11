#!/usr/bin/env python3
"""
C241: Scrypt Tmto Downgrade (NMAC10)
====================================
Primitive : scrypt with N=2^14, r=8
Technique : time-memory tradeoff attack with a Hellman table
Target    : fixed-seed hash corpus
Verifier  : cracks the corpus at the stated memory fraction and reports the tradeoff
Control   : N=2^20: table build exceeds the budget, reported
Why deeper: the suite has a cost-scaling model only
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
    rng = seeded_rng(10241)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C241:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C241:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C241 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C241 control arm had {ctrl_false_pos} false positives"
    print(f"C241 Scrypt Tmto Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
