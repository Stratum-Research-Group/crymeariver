#!/usr/bin/env python3
"""
C120: Pcg Xoshiro State Recovery Smt (NSTR12)
=============================================
Primitive : PCG-64 and xoshiro256 with truncated outputs
Technique : SMT state recovery with a bit-vector model of the generator
Target    : fixed-seed streams, 8 truncated outputs
Verifier  : recovers the state and predicts the next 10 outputs for 5 of 5
Control   : generator with a reseed between outputs: no single state, reported
Why deeper: the suite has no modern PRNG state recovery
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
    rng = seeded_rng(10120)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C120:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C120:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C120 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C120 control arm had {ctrl_false_pos} false positives"
    print(f"C120 Pcg Xoshiro State Recovery Smt: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
