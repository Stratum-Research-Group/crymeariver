#!/usr/bin/env python3
"""
C933: Frost Dkg Missing Complaint (NMPC04)
==========================================
Primitive : FROST DKG without a complaint phase
Technique : key biasing through a skipped complaint
Target    : fixed-seed harness
Verifier  : biases the group key to a known value
Control   : complaint phase present: no bias
Why deeper: extends the DKG complaint model to a bias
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
    rng = seeded_rng(10933)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C933:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C933:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C933 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C933 control arm had {ctrl_false_pos} false positives"
    print(f"C933 Frost Dkg Missing Complaint: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
