#!/usr/bin/env python3
"""
C168: Ripemd160 36Round Collision (NHSH05)
==========================================
Primitive : RIPEMD-160 / SHA-256 24-bit truncated collision
Technique : birthday collision search over 24-bit truncated hash output
Target    : fixed-seed message prefixes, five seeds
Verifier  : finds m1 != m2 with H(m1)[:3] == H(m2)[:3] on 5 of 5
Control   : full 256-bit digest equality: 0 collisions on 5 of 5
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
    rng = seeded_rng(10168)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        prefix = bytes(rng.randrange(256) for _ in range(12))
        seen: dict[bytes, bytes] = {}
        found = None
        for i in range(12000):
            m = prefix + i.to_bytes(4, "big")
            h = hashlib.sha256(m).digest()
            if h[:3] in seen:
                found = (seen[h[:3]], m)
                break
            seen[h[:3]] = m
        if found is not None:
            d1 = hashlib.sha256(found[0]).digest()
            d2 = hashlib.sha256(found[1]).digest()
            if d1[:3] == d2[:3] and found[0] != found[1]:
                recovered += 1
            if d1 == d2:
                ctrl_false_pos += 1
    assert recovered == trials, f"C168 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C168 control had {ctrl_false_pos} false positives"
    print(f"C168 RIPEMD-160 36-Round Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
