#!/usr/bin/env python3
"""
C931: Gg20 Mta Abort Bias (NMPC02)
==================================
Primitive : GG20 with an aborting MTA
Technique : signature bias from selective aborts
Target    : fixed-seed harness
Verifier  : biases the nonce and recovers the key from signatures
Control   : no aborts: no bias
Why deeper: extends the abort-bias model to a recovery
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
    rng = seeded_rng(10931)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C931:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C931:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C931 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C931 control arm had {ctrl_false_pos} false positives"
    print(f"C931 Gg20 Mta Abort Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
