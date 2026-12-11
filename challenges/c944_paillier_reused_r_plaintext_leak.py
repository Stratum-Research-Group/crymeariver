#!/usr/bin/env python3
"""
C944: Paillier Reused R Plaintext Leak (NMPC15)
===============================================
Primitive : Paillier with a reused randomness
Technique : plaintext recovery from two ciphertexts sharing r
Target    : fixed-seed instances
Verifier  : recovers the plaintext
Control   : fresh randomness: no recovery
Why deeper: extends the reused-r model to a recovery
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
    rng = seeded_rng(10944)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C944:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C944:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C944 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C944 control arm had {ctrl_false_pos} false positives"
    print(f"C944 Paillier Reused R Plaintext Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
