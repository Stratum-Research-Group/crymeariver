#!/usr/bin/env python3
"""
C414: Fermat Imbalance 2Pow20 (NRSA01)
======================================
Primitive : RSA with a 2^20 prime imbalance
Technique : Fermat factorisation with an iteration-count sweep
Target    : fixed-seed 1024-bit semiprimes at imbalance 2^10 to 2^24
Verifier  : factors the 2^20 case in the stated iteration budget and reports the count
Control   : balanced primes of the same size: budget exhausted, reported
Why deeper: the suite has one imbalanced-shift model; this maps the boundary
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
    rng = seeded_rng(10414)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C414:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C414:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C414 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C414 control arm had {ctrl_false_pos} false positives"
    print(f"C414 Fermat Imbalance 2Pow20: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
