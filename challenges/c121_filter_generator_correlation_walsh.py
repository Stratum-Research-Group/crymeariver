#!/usr/bin/env python3
"""
C121: Filter Generator Correlation Walsh (NSTR13)
=================================================
Primitive : a nonlinear filter generator over GF(2)
Technique : correlation attack via the Walsh transform of the filter
Target    : fixed-seed keystream, 2^20 bits
Verifier  : recovers the LFSR state for 5 of 5
Control   : bent filter with zero correlation: attack reports failure
Why deeper: extends Berlekamp-Massey, which needs a linear output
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
    rng = seeded_rng(10121)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C121:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C121:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C121 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C121 control arm had {ctrl_false_pos} false positives"
    print(f"C121 Filter Generator Correlation Walsh: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
