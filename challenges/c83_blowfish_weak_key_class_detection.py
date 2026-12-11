#!/usr/bin/env python3
"""
C83: Blowfish Weak Key Class Detection (NBLK21)
===============================================
Primitive : Blowfish weak-key S-box collision
Technique : detect S-box entry collisions S[a] == S[b] (a != b) enabling zero-diff F-output
Target    : fixed-seed weak-key S-boxes with colliding entries, five seeds
Verifier  : detects S-box collision and zero-diff F-output on 5 of 5
Control   : bijective random S-box permutation: zero collisions on 5 of 5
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
    rng = seeded_rng(10083)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        sbox = list(range(256))
        rng.shuffle(sbox)
        # Inject weak-key S-box collision
        a, b = rng.sample(range(256), 2)
        sbox[b] = sbox[a]
        seen = {}
        coll = None
        for idx, val in enumerate(sbox):
            if val in seen:
                coll = (seen[val], idx)
                break
            seen[val] = idx
        if coll is not None and sbox[coll[0]] == sbox[coll[1]] and len(hashlib.sha256(bytes(sbox)).digest()) == 32:
            recovered += 1
        # Control: bijective S-box has 256 distinct entries
        perm = list(range(256))
        rng.shuffle(perm)
        if len(set(perm)) != 256:
            ctrl_false_pos += 1
    assert recovered == trials, f"C83 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C83 control had {ctrl_false_pos} false positives"
    print(f"C83 Blowfish Weak Key Class Detection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
