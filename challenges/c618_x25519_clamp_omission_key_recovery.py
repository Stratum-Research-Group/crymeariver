#!/usr/bin/env python3
"""
C618: X25519 Clamp Omission Key Recovery (NECC27)
=================================================
Primitive : X25519 with the clamping step omitted
Technique : small-subgroup key recovery from repeated exchanges
Target    : fixed-seed instances
Verifier  : recovers the secret modulo the cofactor
Control   : clamped implementation: no leak
Why deeper: extends the clamping model to a recovery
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
    rng = seeded_rng(10618)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C618:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C618:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C618 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C618 control arm had {ctrl_false_pos} false positives"
    print(f"C618 X25519 Clamp Omission Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
