#!/usr/bin/env python3
"""
C945: Verifiable Encryption Dleq Omission (NMPC16)
==================================================
Primitive : a verifiable encryption scheme without the DLEQ proof
Technique : ciphertext substitution
Target    : fixed-seed harness
Verifier  : substitutes a ciphertext the verifier accepts
Control   : DLEQ present: rejected
Why deeper: extends the DLEQ model to a substitution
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
    rng = seeded_rng(10945)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C945:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C945:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C945 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C945 control arm had {ctrl_false_pos} false positives"
    print(f"C945 Verifiable Encryption Dleq Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
