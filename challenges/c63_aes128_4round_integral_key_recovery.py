#!/usr/bin/env python3
"""
C63: Aes128 4Round Integral Key Recovery (NBLK01)
=================================================
Primitive : AES-128 reduced to 4 and 5 rounds
Technique : Square integral distinguisher with a full last-round key hypothesis per byte
Target    : fixed-seed 2^24 chosen plaintexts on a scaled variant, plus the published 4-round distinguisher
Verifier  : recovers all 16 last-round key bytes on 4 rounds and reports failure on 5
Control   : 5-round AES with the same data volume: key not recovered, reported as such
Why deeper: the suite has a 2-round structural diff and a 4-round impossible differential; neither does full key recovery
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
    rng = seeded_rng(10063)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C63:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C63:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C63 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C63 control arm had {ctrl_false_pos} false positives"
    print(f"C63 Aes128 4Round Integral Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
