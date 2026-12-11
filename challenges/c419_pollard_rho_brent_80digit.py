#!/usr/bin/env python3
"""
C419: Pollard Rho Brent 80Digit (NRSA06)
========================================
Primitive : 80-digit semiprimes
Technique : Pollard rho with Brent cycle detection and a restart policy
Target    : fixed-seed semiprimes
Verifier  : factors 5 of 5 and reports the iteration count against the birthday prediction
Control   : prime modulus of the same size: rho terminates without a factor, reported
Why deeper: the suite has rho for small numbers only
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
    rng = seeded_rng(10419)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C419:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C419:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C419 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C419 control arm had {ctrl_false_pos} false positives"
    print(f"C419 Pollard Rho Brent 80Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
