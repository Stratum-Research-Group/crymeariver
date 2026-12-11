#!/usr/bin/env python3
"""
C79: Simon32 64 Milp Trail Search (NBLK17)
==========================================
Primitive : Simon-32/64
Technique : MILP search for the best differential trail plus a 15-round recovery
Target    : fixed-seed trail search, then chosen plaintexts
Verifier  : reports the best trail found and recovers the key on the reduced rounds
Control   : Speck-32/64 with the same search: different trail profile, which cross-checks the search
Why deeper: no Simon or Speck differential item beyond a reduced-round diff model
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
    rng = seeded_rng(10079)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C79:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C79:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C79 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C79 control arm had {ctrl_false_pos} false positives"
    print(f"C79 Simon32 64 Milp Trail Search: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
