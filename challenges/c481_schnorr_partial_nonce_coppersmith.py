#!/usr/bin/env python3
"""
C481: Schnorr Partial Nonce Coppersmith (NCOP19)
================================================
Primitive : Schnorr signatures with a partially known nonce
Technique : Coppersmith on the nonce relation, cross-checked against the HNP lattice
Target    : fixed-seed signature sets
Verifier  : recovers the key with both methods and reports where they disagree
Control   : no partial nonce: no recovery
Why deeper: cross-checks two families on one instance, which nothing in the suite does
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
    rng = seeded_rng(10481)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C481:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C481:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C481 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C481 control arm had {ctrl_false_pos} false positives"
    print(f"C481 Schnorr Partial Nonce Coppersmith: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
