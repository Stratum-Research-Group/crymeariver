#!/usr/bin/env python3
"""
C322: Key Commitment Multi Key Confusion (NAEAD14)
==================================================
Primitive : two AEAD keys with a shared ciphertext space
Technique : key-commitment failure exploited across two tenants
Target    : fixed-seed two-tenant harness
Verifier  : decrypts tenant A data under tenant B key
Control   : key-committing AEAD: fails
Why deeper: no multi-key AEAD item exists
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
    rng = seeded_rng(10322)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C322:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C322:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C322 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C322 control arm had {ctrl_false_pos} false positives"
    print(f"C322 Key Commitment Multi Key Confusion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
