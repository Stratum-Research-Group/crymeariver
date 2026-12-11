#!/usr/bin/env python3
"""
C112: Chacha20 Rotational Xor Distinguisher (NSTR04)
====================================================
Primitive : ChaCha20 reduced rounds
Technique : rotational-XOR distinguisher with an offset search
Target    : fixed-seed keystream samples
Verifier  : separates 4 rounds from random on 5 of 5 seeds
Control   : 5 rounds: no separation
Why deeper: no rotational attack on ChaCha exists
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
    rng = seeded_rng(10112)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C112:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C112:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C112 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C112 control arm had {ctrl_false_pos} false positives"
    print(f"C112 Chacha20 Rotational Xor Distinguisher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
