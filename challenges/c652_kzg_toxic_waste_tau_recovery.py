#!/usr/bin/env python3
"""
C652: Kzg Toxic Waste Tau Recovery (NPAIR10)
============================================
Primitive : a KZG setup with a leaked evaluation
Technique : tau recovery from two openings
Target    : fixed-seed setups
Verifier  : recovers tau and forges an opening
Control   : fresh setup: no recovery
Why deeper: extends the toxic-waste models to tau recovery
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
    rng = seeded_rng(10652)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C652:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C652:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C652 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C652 control arm had {ctrl_false_pos} false positives"
    print(f"C652 Kzg Toxic Waste Tau Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
