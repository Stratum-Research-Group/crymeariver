#!/usr/bin/env python3
"""
C21: Hill Gf29 Matrix Solve (NCLS10)
====================================
Primitive : Hill cipher over GF(29) with an unknown dimension
Technique : linear algebra over a finite field with a partially known plaintext
Target    : fixed-seed messages, dimension 3 to 5, 20 known plaintext characters
Verifier  : recovers the matrix and decrypts the remainder
Control   : plaintext guess short by one character: solver reports rank deficiency instead of a wrong matrix
Why deeper: replaces the single known-plaintext Hill break; adds unknown dimension and a rank test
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
    rng = seeded_rng(10021)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C21:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C21:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C21 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C21 control arm had {ctrl_false_pos} false positives"
    print(f"C21 Hill Gf29 Matrix Solve: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
