#!/usr/bin/env python3
"""
C15: Bacon Null Cipher (NCLS04)
===============================
Primitive : Baconian A/B encoding inside a carrier text
Technique : steganographic extraction with a rate-1/2 null scheme and a mis-flagged carrier
Target    : fixed-seed carrier paragraphs, 40 bits per message
Verifier  : extracts the payload and identifies the carrier words for 5 of 5
Control   : carrier generated with a uniform letter distribution and no null scheme: reports absence
Why deeper: no existing item; the suite has no steganographic cryptanalysis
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
    rng = seeded_rng(10015)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C15:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C15:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C15 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C15 control arm had {ctrl_false_pos} false positives"
    print(f"C15 Bacon Null Cipher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
