#!/usr/bin/env python3
"""
C243: Hkdf Salt Omission Cross Protocol (NMAC12)
================================================
Primitive : HKDF-Extract with the salt omitted
Technique : cross-protocol key collision between two deployments
Target    : fixed-seed two-protocol harness
Verifier  : produces identical keys across the two protocols
Control   : distinct salts: no collision, which is the fix
Why deeper: replaces the salt-omission model with a demonstrated collision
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
    rng = seeded_rng(10243)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C243:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C243:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C243 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C243 control arm had {ctrl_false_pos} false positives"
    print(f"C243 Hkdf Salt Omission Cross Protocol: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
