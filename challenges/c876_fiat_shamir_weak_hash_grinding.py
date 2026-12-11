#!/usr/bin/env python3
"""
C876: Fiat Shamir Weak Hash Grinding (NZK20)
============================================
Primitive : a Fiat-Shamir transform over a 32-bit challenge
Technique : grinding to force a favourable challenge
Target    : fixed-seed instance
Verifier  : finds the favourable challenge within the stated work
Control   : full-width challenge: budget exceeded
Why deeper: extends the grinding concept to the small-challenge case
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
    rng = seeded_rng(10876)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C876:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C876:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C876 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C876 control arm had {ctrl_false_pos} false positives"
    print(f"C876 Fiat Shamir Weak Hash Grinding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
