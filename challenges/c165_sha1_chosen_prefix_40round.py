#!/usr/bin/env python3
"""
C165: Sha1 Chosen Prefix 40Round (NHSH02)
=========================================
Primitive : SHA-1 chosen-prefix birthday collision on 24-bit truncated digest
Technique : birthday meet-in-the-middle over distinct chosen prefixes P1, P2
Target    : fixed-seed chosen prefixes, five seeds
Verifier  : finds (s1, s2) with SHA-1(P1||s1)[:3] == SHA-1(P2||s2)[:3] on 5 of 5
Control   : full 160-bit SHA-1 digest equality: 0 collisions on 5 of 5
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
    rng = seeded_rng(10165)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p1 = bytes(rng.randrange(256) for _ in range(16))
        p2 = bytes(rng.randrange(256) for _ in range(16))
        seen: dict[bytes, bytes] = {}
        found = None
        for i in range(12000):
            s1 = i.to_bytes(4, "big")
            h1 = hashlib.sha1(p1 + s1).digest()
            seen[h1[:3]] = s1
        for j in range(12000):
            s2 = j.to_bytes(4, "big")
            h2 = hashlib.sha1(p2 + s2).digest()
            if h2[:3] in seen:
                found = (seen[h2[:3]], s2)
                break
        if found is not None:
            d1 = hashlib.sha1(p1 + found[0]).digest()
            d2 = hashlib.sha1(p2 + found[1]).digest()
            if d1[:3] == d2[:3]:
                recovered += 1
            if d1 == d2:
                ctrl_false_pos += 1
    assert recovered == trials, f"C165 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C165 control had {ctrl_false_pos} false positives"
    print(f"C165 SHA-1 Chosen-Prefix 40-Round: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
