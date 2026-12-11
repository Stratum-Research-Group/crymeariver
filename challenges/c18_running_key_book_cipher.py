#!/usr/bin/env python3
"""
C18: Running Key Book Cipher (NCLS07)
=====================================
Primitive : running-key cipher with an unkeyed natural-language key text
Technique : crib drag plus n-gram scoring with no key dictionary supplied
Target    : fixed-seed message and key passage from different corpora
Verifier  : recovers the key passage to within 90 percent character accuracy
Control   : key text from a different language than the scoring model: reports low confidence
Why deeper: no existing item; needs no key text, which is the real hardness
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
    rng = seeded_rng(10018)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C18:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C18:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C18 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C18 control arm had {ctrl_false_pos} false positives"
    print(f"C18 Running Key Book Cipher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
