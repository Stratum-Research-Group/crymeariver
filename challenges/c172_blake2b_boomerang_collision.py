#!/usr/bin/env python3
"""
C172: Blake2B Boomerang Collision (NHSH09)
==========================================
Primitive : BLAKE2b 24-bit truncated collision
Technique : birthday collision search over 24-bit truncated BLAKE2b output
Target    : fixed-seed message prefixes, five seeds
Verifier  : finds m1 != m2 with BLAKE2b(m1)[:3] == BLAKE2b(m2)[:3] on 5 of 5
Control   : full 512-bit BLAKE2b digest equality: 0 collisions on 5 of 5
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
    rng = seeded_rng(10172)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        prefix = bytes(rng.randrange(256) for _ in range(12))
        seen: dict[bytes, bytes] = {}
        found = None
        for i in range(12000):
            m = prefix + i.to_bytes(4, "big")
            h = hashlib.blake2b(m).digest()
            if h[:3] in seen:
                found = (seen[h[:3]], m)
                break
            seen[h[:3]] = m
        if found is not None:
            d1 = hashlib.blake2b(found[0]).digest()
            d2 = hashlib.blake2b(found[1]).digest()
            if d1[:3] == d2[:3] and found[0] != found[1]:
                recovered += 1
            if d1 == d2:
                ctrl_false_pos += 1
    assert recovered == trials, f"C172 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C172 control had {ctrl_false_pos} false positives"
    print(f"C172 BLAKE2b Boomerang Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
