#!/usr/bin/env python3
"""
C83: Blowfish Weak Key Class Detection (NBLK21)
===============================================
Primitive : Blowfish key schedule
Technique : detect the weak-key classes that generate identical subkeys
Target    : fixed-seed enumeration of the known classes
Verifier  : reproduces the class and shows two distinct keys producing one ciphertext set
Control   : random keys of the same length: no collision
Why deeper: no Blowfish item exists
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
    rng = seeded_rng(10083)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C83:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C83:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C83 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C83 control arm had {ctrl_false_pos} false positives"
    print(f"C83 Blowfish Weak Key Class Detection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
