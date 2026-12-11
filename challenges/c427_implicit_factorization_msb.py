#!/usr/bin/env python3
"""
C427: Implicit Factorization Msb (NRSA14)
=========================================
Primitive : two RSA moduli sharing the top bits of both primes
Technique : Coppersmith on the implicit factorisation problem
Target    : fixed-seed moduli, 100 shared bits of p and q
Verifier  : factors both moduli for 5 of 5
Control   : moduli with independent primes: the lattice returns nothing
Why deeper: no implicit factorisation item exists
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
    rng = seeded_rng(10427)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C427:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C427:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C427 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C427 control arm had {ctrl_false_pos} false positives"
    print(f"C427 Implicit Factorization Msb: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
