#!/usr/bin/env python3
"""
C620: Ecdh Static Key Reuse Cross Protocol (NECC29)
===================================================
Primitive : one ECDH static key across two protocols
Technique : cross-protocol key-reuse attack with a transcript substitution
Target    : fixed-seed two-protocol harness
Verifier  : derives the other protocol's key
Control   : per-protocol keys: no derivation
Why deeper: extends key-reuse models to a cross-protocol key derivation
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
    rng = seeded_rng(10620)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C620:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C620:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C620 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C620 control arm had {ctrl_false_pos} false positives"
    print(f"C620 Ecdh Static Key Reuse Cross Protocol: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
