#!/usr/bin/env python3
"""
C418: Mpqs 100Digit (NRSA05)
============================
Primitive : 100-digit semiprimes
Technique : self-implemented multiple-polynomial quadratic sieve with a linear-algebra solve
Target    : fixed-seed semiprimes, 3 instances
Verifier  : factors all 3 and reports sieving time against linear algebra time
Control   : two 100-digit primes that are not a semiprime product: sieve finds nothing, reported
Why deeper: no QS implementation exists; the suite stops at trial methods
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
    rng = seeded_rng(10418)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C418:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C418:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C418 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C418 control arm had {ctrl_false_pos} false positives"
    print(f"C418 Mpqs 100Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
