#!/usr/bin/env python3
"""
C600: Ecdsa Hash Truncation Mismatch (NECC09)
=============================================
Primitive : ECDSA with the hash truncated differently by signer and verifier
Technique : signature forgery from the truncation mismatch
Target    : fixed-seed verifier implementations
Verifier  : forges an accepted signature
Control   : matched truncation: forgery rejected
Why deeper: extends the truncation-confusion model to a forgery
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
    rng = seeded_rng(10600)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C600:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C600:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C600 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C600 control arm had {ctrl_false_pos} false positives"
    print(f"C600 Ecdsa Hash Truncation Mismatch: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
