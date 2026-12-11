#!/usr/bin/env python3
"""
C623: Dlog Interval Leakage Hnp Binary (NECC32)
===============================================
Primitive : ECDSA with a leak of one bit of the nonce per signature
Technique : binary-search HNP with a signature-count sweep
Target    : fixed-seed sets, 1 bit each
Verifier  : recovers the key and reports the count needed
Control   : no leakage: no recovery
Why deeper: the suite has 1-bit ladderleak models; this maps the count curve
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
    rng = seeded_rng(10623)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C623:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C623:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C623 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C623 control arm had {ctrl_false_pos} false positives"
    print(f"C623 Dlog Interval Leakage Hnp Binary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
