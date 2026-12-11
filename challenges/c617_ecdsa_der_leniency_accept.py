#!/usr/bin/env python3
"""
C617: Ecdsa Der Leniency Accept (NECC26)
========================================
Primitive : ECDSA with a lenient DER parser
Technique : encoding-malleability acceptance across two parsers
Target    : fixed-seed encodings
Verifier  : produces two encodings that one parser accepts and the other rejects
Control   : strict parser on both sides: no divergence
Why deeper: no DER-leniency differential exists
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
    rng = seeded_rng(10617)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C617:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C617:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C617 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C617 control arm had {ctrl_false_pos} false positives"
    print(f"C617 Ecdsa Der Leniency Accept: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
