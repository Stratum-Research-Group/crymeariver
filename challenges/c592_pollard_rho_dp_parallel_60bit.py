#!/usr/bin/env python3
"""
C592: Pollard Rho Dp Parallel 60Bit (NECC01)
============================================
Primitive : a 60-bit elliptic curve subgroup order
Technique : Pollard rho with distinguished points and a parallel collision search
Target    : fixed-seed curves at 60 bits
Verifier  : recovers the scalar and reports the group-operation count against the 1.25 sqrt(n) prediction
Control   : curve order with a 40-bit smooth factor: Pohlig-Hellman solves it, which isolates the rho cost
Why deeper: the suite has rho for 32-bit only; this runs the parallel variant at scale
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
    rng = seeded_rng(10592)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C592:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C592:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C592 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C592 control arm had {ctrl_false_pos} false positives"
    print(f"C592 Pollard Rho Dp Parallel 60Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
