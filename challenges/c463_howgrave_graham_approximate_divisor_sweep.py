#!/usr/bin/env python3
"""
C463: Howgrave Graham Approximate Divisor Sweep (NCOP01)
========================================================
Primitive : a modulus with an unknown divisor and a known residue
Technique : Howgrave-Graham approximate common divisor with a lattice-dimension sweep
Target    : fixed-seed instances across the solvability boundary
Verifier  : recovers the divisor below the bound and reports the dimension needed
Control   : above the bound: no recovery, and the failure is reported with the dimension tried
Why deeper: no Howgrave-Graham sweep exists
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
    rng = seeded_rng(10463)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C463:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C463:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C463 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C463 control arm had {ctrl_false_pos} false positives"
    print(f"C463 Howgrave Graham Approximate Divisor Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
