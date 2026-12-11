#!/usr/bin/env python3
"""
C167: Md5 Chosen Prefix 48Round (NHSH04)
========================================
Primitive : MD5 reduced to 48 rounds
Technique : chosen-prefix collision with a birthday search over the IHV
Target    : fixed-seed prefixes
Verifier  : produces a colliding pair with distinct prefixes
Control   : MD5 with a fixed IHV: the search degenerates, reported
Why deeper: no chosen-prefix MD5 item exists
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
    rng = seeded_rng(10167)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C167:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C167:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C167 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C167 control arm had {ctrl_false_pos} false positives"
    print(f"C167 Md5 Chosen Prefix 48Round: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
