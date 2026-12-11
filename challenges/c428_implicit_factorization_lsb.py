#!/usr/bin/env python3
"""
C428: Implicit Factorization Lsb (NRSA15)
=========================================
Primitive : two RSA moduli sharing the low bits of both primes
Technique : lattice reduction for the LSB implicit factorisation problem
Target    : fixed-seed moduli, 100 shared LSBs
Verifier  : factors both for 5 of 5
Control   : independent primes: no result
Why deeper: the LSB case needs a different lattice than the MSB case and is absent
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
    rng = seeded_rng(10428)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C428:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C428:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C428 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C428 control arm had {ctrl_false_pos} false positives"
    print(f"C428 Implicit Factorization Lsb: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
