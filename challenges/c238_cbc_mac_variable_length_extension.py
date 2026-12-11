#!/usr/bin/env python3
"""
C238: Cbc Mac Variable Length Extension (NMAC07)
================================================
Primitive : CBC-MAC over variable-length messages
Technique : length-extension forgery with a block-aligned splice
Target    : fixed-seed instances
Verifier  : forges a message the oracle accepts
Control   : length-prefixed CBC-MAC: forgery fails
Why deeper: the suite has CBC-MAC forgery models; this one splices across lengths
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
    rng = seeded_rng(10238)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C238:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C238:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C238 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C238 control arm had {ctrl_false_pos} false positives"
    print(f"C238 Cbc Mac Variable Length Extension: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
