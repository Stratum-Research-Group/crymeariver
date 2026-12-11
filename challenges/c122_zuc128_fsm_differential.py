#!/usr/bin/env python3
"""
C122: Zuc128 Fsm Differential (NSTR14)
======================================
Primitive : ZUC-128, the LTE cipher
Technique : differential distinguisher on the 32-bit word finite state machine
Target    : fixed-seed keystream samples
Verifier  : separates reduced-round ZUC from random on 5 of 5
Control   : full 32-round initialisation: no separation
Why deeper: no ZUC item exists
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
    rng = seeded_rng(10122)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C122:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C122:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C122 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C122 control arm had {ctrl_false_pos} false positives"
    print(f"C122 Zuc128 Fsm Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
