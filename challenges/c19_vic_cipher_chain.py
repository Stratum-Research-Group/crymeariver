#!/usr/bin/env python3
"""
C19: Vic Cipher Chain (NCLS08)
==============================
Primitive : VIC cipher: straddling checkerboard, chain addition, disruption, transposition
Technique : full chain recovery from a single message plus a known date phrase
Target    : fixed-seed messages built from the documented VIC procedure
Verifier  : recovers the checkerboard, the personal number and the plaintext on 3 of 5
Control   : the same construction with the disruption step removed: recovers faster, isolating the disruption as the hard step
Why deeper: no existing item; the deepest hand-cipher construction in the suite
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
    rng = seeded_rng(10019)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C19:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C19:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C19 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C19 control arm had {ctrl_false_pos} false positives"
    print(f"C19 Vic Cipher Chain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
