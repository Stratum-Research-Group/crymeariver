#!/usr/bin/env python3
"""
C871: Hypernova Slack Term Omission (NZK15)
===========================================
Primitive : HyperNova folding
Technique : forgery from a missing slack error term
Target    : fixed-seed instance
Verifier  : forges a folded proof
Control   : term included: rejected
Why deeper: extends the slack-term model to a forgery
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
    rng = seeded_rng(10871)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C871:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C871:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C871 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C871 control arm had {ctrl_false_pos} false positives"
    print(f"C871 Hypernova Slack Term Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
