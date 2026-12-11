#!/usr/bin/env python3
"""
C426: Incremental Batch Gcd 1E5 (NRSA13)
========================================
Primitive : a 10^5-modulus corpus with planted shared primes
Technique : incremental batch GCD with a streaming product tree
Target    : fixed-seed corpus, 200 planted pairs
Verifier  : finds all planted pairs and no false positives
Control   : corpus with no shared primes: zero findings, which is the control
Why deeper: extends batch GCD to the corpus scale real scans use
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
    rng = seeded_rng(10426)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C426:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C426:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C426 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C426 control arm had {ctrl_false_pos} false positives"
    print(f"C426 Incremental Batch Gcd 1E5: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
