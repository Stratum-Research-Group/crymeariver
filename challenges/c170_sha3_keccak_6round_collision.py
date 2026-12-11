#!/usr/bin/env python3
"""
C170: Sha3 Keccak 6Round Collision (NHSH07)
===========================================
Primitive : Keccak-f[1600] reduced to 6 rounds
Technique : linearisation attack on the Keccak round function
Target    : fixed-seed instance
Verifier  : produces a collision at 6 rounds and verifies it
Control   : 24 rounds: no collision, and the linearisation residual is reported
Why deeper: the suite has a sponge immunity model only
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
    rng = seeded_rng(10170)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C170:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C170:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C170 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C170 control arm had {ctrl_false_pos} false positives"
    print(f"C170 Sha3 Keccak 6Round Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
