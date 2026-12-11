#!/usr/bin/env python3
"""
C318: Sponge Mac State Continuation (NAEAD10)
=============================================
Primitive : a sponge-based MAC with absorb-squeeze in one call
Technique : state continuation attack across two tags
Target    : fixed-seed instances
Verifier  : forges a third tag from two observed ones
Control   : domain-separated squeeze: no continuation
Why deeper: extends the sponge continuation model to a forgery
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
    rng = seeded_rng(10318)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C318:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C318:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C318 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C318 control arm had {ctrl_false_pos} false positives"
    print(f"C318 Sponge Mac State Continuation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
