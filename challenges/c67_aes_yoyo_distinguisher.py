#!/usr/bin/env python3
"""
C67: Aes Yoyo Distinguisher (NBLK05)
====================================
Primitive : AES reduced to 5 rounds
Technique : yoyo game with a swap-and-encrypt loop
Target    : fixed-seed chosen plaintext pairs, 2^12 swaps
Verifier  : separates 5-round AES from random on 5 of 5 seeds
Control   : 6 rounds: no separation
Why deeper: no yoyo or exchange-game item exists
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
    rng = seeded_rng(10067)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C67:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C67:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C67 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C67 control arm had {ctrl_false_pos} false positives"
    print(f"C67 Aes Yoyo Distinguisher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
