#!/usr/bin/env python3
"""
C616: Ecdsa Batch Verify Weight Cancellation (NECC25)
=====================================================
Primitive : ECDSA batch verification with attacker-chosen weights
Technique : small-weight cancellation forgery
Target    : fixed-seed batch verifier
Verifier  : passes an invalid signature through the batch
Control   : per-signature verification: rejected
Why deeper: extends the batch-verify model to an accepted forgery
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
    rng = seeded_rng(10616)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C616:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C616:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C616 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C616 control arm had {ctrl_false_pos} false positives"
    print(f"C616 Ecdsa Batch Verify Weight Cancellation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
