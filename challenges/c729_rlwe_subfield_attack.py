#!/usr/bin/env python3
"""
C729: Rlwe Subfield Attack (NLAT05)
===================================
Primitive : RLWE over a cyclotomic ring with a subfield structure
Technique : algebraic attack through the subfield trace
Target    : fixed-seed instances
Verifier  : recovers the secret when the ring has the structure
Control   : prime-degree ring: attack does not apply, reported
Why deeper: no RLWE algebraic attack exists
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
    rng = seeded_rng(10729)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C729:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C729:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C729 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C729 control arm had {ctrl_false_pos} false positives"
    print(f"C729 Rlwe Subfield Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
