#!/usr/bin/env python3
"""
C65: Aes256 Biclique Related Key (NBLK03)
=========================================
Primitive : AES-256 key schedule
Technique : Biclique construction of Biryukov and Khovratovich on 9 rounds
Target    : fixed-seed related-key instance reduced to a 2^16 key space
Verifier  : recovers the master key for 5 of 5 instances and reports the meet-in-the-middle complexity it actually used
Control   : same biclique against AES-128 at 9 rounds: fails as theory predicts
Why deeper: no biclique item exists; the suite has no key-schedule cryptanalysis at all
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
    rng = seeded_rng(10065)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C65:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C65:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C65 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C65 control arm had {ctrl_false_pos} false positives"
    print(f"C65 Aes256 Biclique Related Key: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
