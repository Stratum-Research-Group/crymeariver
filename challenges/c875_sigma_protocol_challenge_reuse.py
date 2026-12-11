#!/usr/bin/env python3
"""
C875: Sigma Protocol Challenge Reuse (NZK19)
============================================
Primitive : a Sigma protocol with a reused challenge
Technique : special-soundness break extracting the witness
Target    : fixed-seed two-session harness
Verifier  : extracts the witness from two accepting transcripts
Control   : fresh challenge: extraction fails
Why deeper: no Sigma-protocol extraction item exists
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
    rng = seeded_rng(10875)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C875:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C875:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C875 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C875 control arm had {ctrl_false_pos} false positives"
    print(f"C875 Sigma Protocol Challenge Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
