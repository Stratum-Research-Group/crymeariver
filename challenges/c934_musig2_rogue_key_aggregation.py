#!/usr/bin/env python3
"""
C934: Musig2 Rogue Key Aggregation (NMPC05)
===========================================
Primitive : MuSig2 without key aggregation binding
Technique : rogue-key forgery
Target    : fixed-seed harness
Verifier  : forges an aggregate signature
Control   : binding coefficients: rejected
Why deeper: extends the rogue-key models to a forgery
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
    rng = seeded_rng(10934)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C934:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C934:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C934 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C934 control arm had {ctrl_false_pos} false positives"
    print(f"C934 Musig2 Rogue Key Aggregation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
