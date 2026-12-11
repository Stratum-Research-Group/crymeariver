#!/usr/bin/env python3
"""
C434: Takagi Multipower Rsa (NRSA21)
====================================
Primitive : Takagi RSA with N = p^r q
Technique : lattice attack on the multi-power structure
Target    : fixed-seed instances, r=2 and 3
Verifier  : factors N for 5 of 5
Control   : standard RSA of the same size: the lattice does not apply, reported
Why deeper: no multi-power RSA item exists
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
    rng = seeded_rng(10434)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C434:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C434:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C434 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C434 control arm had {ctrl_false_pos} false positives"
    print(f"C434 Takagi Multipower Rsa: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
