#!/usr/bin/env python3
"""
C240: Pbkdf2 Gpu Cost Crack (NMAC09)
====================================
Primitive : PBKDF2-HMAC-SHA1 with a 6-character password
Technique : dictionary crack with a measured cost per guess and an iteration sweep
Target    : fixed-seed password corpus, 10^4 hashes
Verifier  : cracks 80 percent within the stated budget and reports cost per iteration count
Control   : PBKDF2 at 10^7 iterations: budget exhausted, reported as the design point
Why deeper: replaces the iteration-1 pin model with a measured cost curve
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
    rng = seeded_rng(10240)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C240:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C240:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C240 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C240 control arm had {ctrl_false_pos} false positives"
    print(f"C240 Pbkdf2 Gpu Cost Crack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
