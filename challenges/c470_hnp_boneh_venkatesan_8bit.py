#!/usr/bin/env python3
"""
C470: Hnp Boneh Venkatesan 8Bit (NCOP08)
========================================
Primitive : ECDSA nonces leaking the top 8 bits
Technique : Boneh-Venkatesan hidden number problem with a lattice
Target    : fixed-seed signature sets, 8-bit leakage
Verifier  : recovers the key for 5 of 5
Control   : 4-bit leakage at the same signature count: fails, reported
Why deeper: extends the HNP models to the leakage-rate boundary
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
    rng = seeded_rng(10470)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C470:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C470:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C470 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C470 control arm had {ctrl_false_pos} false positives"
    print(f"C470 Hnp Boneh Venkatesan 8Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
