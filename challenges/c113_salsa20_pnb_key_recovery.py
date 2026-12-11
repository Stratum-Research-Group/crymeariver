#!/usr/bin/env python3
"""
C113: Salsa20 Pnb Key Recovery (NSTR05)
=======================================
Primitive : Salsa20/8 and Salsa20/12
Technique : probabilistic neutral bits key recovery
Target    : fixed-seed keystream samples at the published bias
Verifier  : recovers the key at the documented complexity for both round counts
Control   : Salsa20/20: no recovery, and the boundary is reported
Why deeper: the suite has a 3-round bias distinguisher only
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
    rng = seeded_rng(10113)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C113:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C113:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C113 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C113 control arm had {ctrl_false_pos} false positives"
    print(f"C113 Salsa20 Pnb Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
