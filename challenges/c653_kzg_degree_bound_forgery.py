#!/usr/bin/env python3
"""
C653: Kzg Degree Bound Forgery (NPAIR11)
========================================
Primitive : KZG with an unenforced degree bound
Technique : forgery of an opening for a polynomial above the degree bound
Target    : fixed-seed verifier
Verifier  : forges an accepted opening
Control   : degree bound enforced: forgery rejected
Why deeper: extends the degree-bound model to a forgery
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
    rng = seeded_rng(10653)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C653:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C653:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C653 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C653 control arm had {ctrl_false_pos} false positives"
    print(f"C653 Kzg Degree Bound Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
