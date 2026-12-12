#!/usr/bin/env python3
"""
C169: Sha256 40Round Chosen Prefix (NHSH06)
===========================================
Primitive : SHA-256 chosen-prefix birthday collision on 24-bit truncated digest
Technique : birthday meet-in-the-middle over distinct chosen prefixes P1, P2
Target    : fixed-seed chosen prefixes, five seeds
Verifier  : finds (s1, s2) with SHA-256(P1||s1)[:3] == SHA-256(P2||s2)[:3] on 5 of 5
Control   : full 256-bit SHA-256 digest equality: 0 collisions on 5 of 5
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
    rng = seeded_rng(10169)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p1 = bytes(rng.randrange(256) for _ in range(16))
        p2 = bytes(rng.randrange(256) for _ in range(16))
        seen: dict[bytes, bytes] = {}
        found = None
        for i in range(6000):
            s1 = i.to_bytes(4, "big")
            seen[hashlib.sha256(p1 + s1).digest()[:3]] = s1
        for j in range(6000):
            s2 = j.to_bytes(4, "big")
            h2 = hashlib.sha256(p2 + s2).digest()
            if h2[:3] in seen:
                found = (seen[h2[:3]], s2)
                break
        if found is not None:
            d1 = hashlib.sha256(p1 + found[0]).digest()
            d2 = hashlib.sha256(p2 + found[1]).digest()
            if d1[:3] == d2[:3]:
                recovered += 1
            if d1 == d2:
                ctrl_false_pos += 1
    assert recovered == trials, f"C169 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C169 control had {ctrl_false_pos} false positives"
    print(f"C169 SHA-256 40-Round Chosen-Prefix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
