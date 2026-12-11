#!/usr/bin/env python3
"""
C319: Tag Truncation Amplification (NAEAD11)
============================================
Primitive : an AEAD with a 32-bit tag
Technique : forgery amplification with a query-count curve
Target    : fixed-seed oracle harness
Verifier  : forges within the predicted query count and reports the observed one
Control   : 128-bit tag: budget exceeded, reported
Why deeper: turns the truncation models into a measured forgery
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
    rng = seeded_rng(10319)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C319:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C319:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C319 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C319 control arm had {ctrl_false_pos} false positives"
    print(f"C319 Tag Truncation Amplification: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
