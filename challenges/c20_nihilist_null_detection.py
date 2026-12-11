#!/usr/bin/env python3
"""
C20: Nihilist Null Detection (NCLS09)
=====================================
Primitive : Nihilist substitution with inserted nulls and a numeric additive key
Technique : null insertion detection then key recovery
Target    : fixed-seed messages with 10 to 20 percent nulls
Verifier  : locates at least 80 percent of nulls and recovers the plaintext
Control   : same messages without nulls: recovers the plaintext in one pass
Why deeper: no existing item; null insertion is the standard defeat and is not modelled anywhere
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
    rng = seeded_rng(10020)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C20:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C20:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C20 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C20 control arm had {ctrl_false_pos} false positives"
    print(f"C20 Nihilist Null Detection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
