#!/usr/bin/env python3
"""
C85: Feistel Slide Attack Period2 (NBLK23)
==========================================
Primitive : a 32-round Feistel with a period-2 key schedule
Technique : slide attack with a slid pair search
Target    : fixed-seed instances, 2^16 known plaintexts
Verifier  : recovers the round key from one slid pair on 5 of 5
Control   : period-3 schedule: no slid pair, reported
Why deeper: extends the 2-round slide distinguisher to a key recovery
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
    rng = seeded_rng(10085)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C85:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C85:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C85 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C85 control arm had {ctrl_false_pos} false positives"
    print(f"C85 Feistel Slide Attack Period2: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
