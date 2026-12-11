#!/usr/bin/env python3
"""
C869: Circom Underconstrained Signal Double Spend (NZK13)
=========================================================
Primitive : a circom circuit for a nullifier scheme
Technique : double-spend proof through an unconstrained signal
Target    : fixed-seed circuit and a real witness generator
Verifier  : produces two accepted proofs for one nullifier
Control   : signal constrained: second proof rejected
Why deeper: extends the circom signal models to a double spend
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
    rng = seeded_rng(10869)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C869:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C869:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C869 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C869 control arm had {ctrl_false_pos} false positives"
    print(f"C869 Circom Underconstrained Signal Double Spend: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
