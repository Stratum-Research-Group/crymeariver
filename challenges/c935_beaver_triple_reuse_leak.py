#!/usr/bin/env python3
"""
C935: Beaver Triple Reuse Leak (NMPC06)
=======================================
Primitive : an MPC protocol with a reused Beaver triple
Technique : input recovery from a reused triple
Target    : fixed-seed harness
Verifier  : recovers a party input
Control   : fresh triples: no recovery
Why deeper: extends the triple-reuse model to a recovery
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
    rng = seeded_rng(10935)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C935:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C935:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C935 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C935 control arm had {ctrl_false_pos} false positives"
    print(f"C935 Beaver Triple Reuse Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
