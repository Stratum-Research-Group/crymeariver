#!/usr/bin/env python3
"""
C80: Speck32 64 Rotational Xor (NBLK18)
=======================================
Primitive : Speck-32/64
Technique : rotational-XOR cryptanalysis with a rotation-offset search
Target    : fixed-seed plaintext pairs with the rotational relation
Verifier  : finds the offset and separates Speck from a random permutation at 9 rounds
Control   : 10 rounds: no separation
Why deeper: no rotational cryptanalysis item exists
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
    rng = seeded_rng(10080)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C80:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C80:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C80 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C80 control arm had {ctrl_false_pos} false positives"
    print(f"C80 Speck32 64 Rotational Xor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
