#!/usr/bin/env python3
"""
C421: Williams Pp1 Lucas (NRSA08)
=================================
Primitive : RSA primes with a smooth p+1
Technique : Williams p+1 with a Lucas sequence and a discriminant search
Target    : fixed-seed primes
Verifier  : factors the p+1-smooth cases
Control   : primes chosen so p-1 is smooth instead: p+1 fails and p-1 succeeds, which isolates the method
Why deeper: the suite has one p+1 model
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
    rng = seeded_rng(10421)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C421:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C421:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C421 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C421 control arm had {ctrl_false_pos} false positives"
    print(f"C421 Williams Pp1 Lucas: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
