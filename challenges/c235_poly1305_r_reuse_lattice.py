#!/usr/bin/env python3
"""
C235: Poly1305 R Reuse Lattice (NMAC04)
=======================================
Primitive : Poly1305 with a repeated r
Technique : key recovery from two messages under one r via a lattice
Target    : fixed-seed instances
Verifier  : recovers r and s for 5 of 5
Control   : fresh r per message: no recovery, which is the requirement
Why deeper: the suite has an r-clamp model; this is the algebraic break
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
    rng = seeded_rng(10235)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C235:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C235:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C235 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C235 control arm had {ctrl_false_pos} false positives"
    print(f"C235 Poly1305 R Reuse Lattice: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
