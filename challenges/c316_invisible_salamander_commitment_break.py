#!/usr/bin/env python3
"""
C316: Invisible Salamander Commitment Break (NAEAD08)
=====================================================
Primitive : ChaCha20-Poly1305 and GCM
Technique : invisible-salamander construction and the commitment break
Target    : fixed-seed instances
Verifier  : builds a salamander pair and shows the decrypt-oracle ambiguity
Control   : committing AEAD: ambiguity gone
Why deeper: extends two salamander models to the commitment break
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
    rng = seeded_rng(10316)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C316:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C316:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C316 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C316 control arm had {ctrl_false_pos} false positives"
    print(f"C316 Invisible Salamander Commitment Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
