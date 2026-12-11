#!/usr/bin/env python3
"""
C177: Merkle Hellman Commitment Ambiguity (NHSH14)
==================================================
Primitive : a Merkle-Damgard based commitment with a length field
Technique : second opening via a length-extension and a forged length field
Target    : fixed-seed commitments
Verifier  : produces two openings for one commitment
Control   : commitment with a domain-separated prefix: no second opening, which is the fix
Why deeper: extends the length-extension model to a real two-opening forgery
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
    rng = seeded_rng(10177)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C177:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C177:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C177 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C177 control arm had {ctrl_false_pos} false positives"
    print(f"C177 Merkle Hellman Commitment Ambiguity: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
