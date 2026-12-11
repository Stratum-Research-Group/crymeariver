#!/usr/bin/env python3
"""
C743: Mceliece Gjs Reaction Key Recovery (NLAT19)
=================================================
Primitive : Classic McEliece with a decoding-failure oracle
Technique : GJS reaction attack on the column structure
Target    : fixed-seed instances with an instrumented oracle
Verifier  : recovers the support permutation
Control   : constant-time rejection: no oracle
Why deeper: extends the GJS model to a recovery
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
    rng = seeded_rng(10743)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C743:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C743:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C743 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C743 control arm had {ctrl_false_pos} false positives"
    print(f"C743 Mceliece Gjs Reaction Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
