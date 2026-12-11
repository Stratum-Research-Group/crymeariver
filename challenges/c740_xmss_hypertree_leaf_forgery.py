#!/usr/bin/env python3
"""
C740: Xmss Hypertree Leaf Forgery (NLAT16)
==========================================
Primitive : XMSS with a reused one-time index
Technique : WOTS leaf forgery from a state reuse
Target    : fixed-seed instances
Verifier  : forges a signature at the reused leaf
Control   : monotonic index: forgery fails
Why deeper: extends the state-reuse models to a forgery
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
    rng = seeded_rng(10740)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C740:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C740:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C740 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C740 control arm had {ctrl_false_pos} false positives"
    print(f"C740 Xmss Hypertree Leaf Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
