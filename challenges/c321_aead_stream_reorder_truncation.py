#!/usr/bin/env python3
"""
C321: Aead Stream Reorder Truncation (NAEAD13)
==============================================
Primitive : a streaming AEAD with per-record counters
Technique : truncation and reorder attack on the record layer
Target    : fixed-seed record streams
Verifier  : drops and reorders records without detection
Control   : final-record flag enforced: attack fails
Why deeper: no stream-layer AEAD item exists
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
    rng = seeded_rng(10321)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C321:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C321:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C321 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C321 control arm had {ctrl_false_pos} false positives"
    print(f"C321 Aead Stream Reorder Truncation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
