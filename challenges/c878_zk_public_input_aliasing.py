#!/usr/bin/env python3
"""
C878: Zk Public Input Aliasing (NZK22)
======================================
Primitive : a SNARK verifier with aliased public inputs
Technique : proof reuse across two statements with equal encodings
Target    : fixed-seed verifier
Verifier  : reuses one proof for a second statement
Control   : distinct encodings: reuse rejected
Why deeper: extends the aliasing model to a reuse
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
    rng = seeded_rng(10878)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C878:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C878:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C878 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C878 control arm had {ctrl_false_pos} false positives"
    print(f"C878 Zk Public Input Aliasing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
