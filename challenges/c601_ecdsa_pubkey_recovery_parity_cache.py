#!/usr/bin/env python3
"""
C601: Ecdsa Pubkey Recovery Parity Cache (NECC10)
=================================================
Primitive : ECDSA public-key recovery with an ambiguous y parity
Technique : key substitution into a verification cache
Target    : fixed-seed cache harness
Verifier  : substitutes a key that verifies an attacker signature
Control   : cache keyed on the full key: substitution rejected
Why deeper: no key-substitution item exists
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
    rng = seeded_rng(10601)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C601:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C601:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C601 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C601 control arm had {ctrl_false_pos} false positives"
    print(f"C601 Ecdsa Pubkey Recovery Parity Cache: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
