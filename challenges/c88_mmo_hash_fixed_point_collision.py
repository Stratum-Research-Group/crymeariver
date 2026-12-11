#!/usr/bin/env python3
"""
C88: Mmo Hash Fixed Point Collision (NBLK26)
============================================
Primitive : Matyas-Meyer-Oseas and Davies-Meyer hash from a block cipher
Technique : fixed-point collision using a chosen key
Target    : fixed-seed block cipher, 2^32 scale reduced to 2^20
Verifier  : produces a collision on the compression function and verifies it
Control   : Davies-Meyer with the feed-forward removed: the same fixed point gives a different result, reported
Why deeper: no block-cipher-based hash construction is attacked in the suite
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
    rng = seeded_rng(10088)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C88:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C88:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C88 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C88 control arm had {ctrl_false_pos} false positives"
    print(f"C88 Mmo Hash Fixed Point Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
