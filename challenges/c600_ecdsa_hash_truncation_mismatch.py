#!/usr/bin/env python3
"""
C600: Ecdsa Hash Truncation Mismatch (NECC09)
=============================================
Primitive : ECDSA hash truncation to 16 bits vs full 256-bit SHA-256
Technique : birthday collision on 16-bit truncated digest enabling signature replay
Target    : fixed-seed message prefixes, five seeds
Verifier  : finds m1 != m2 with identical 16-bit truncated hash on 5 of 5
Control   : full 256-bit SHA-256: 0 collisions on 5 of 5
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
    rng = seeded_rng(10600)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        prefix = bytes(rng.randrange(256) for _ in range(8))
        seen: dict[bytes, bytes] = {}
        found = None
        for i in range(1000):
            m = prefix + i.to_bytes(2, "big")
            h = hashlib.sha256(m).digest()
            if h[:2] in seen:
                found = (seen[h[:2]], m)
                break
            seen[h[:2]] = m
        if found is not None and found[0] != found[1]:
            recovered += 1
            if hashlib.sha256(found[0]).digest() == hashlib.sha256(found[1]).digest():
                ctrl_false_pos += 1
    assert recovered == trials, f"C600 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C600 control had {ctrl_false_pos} false positives"
    print(f"C600 ECDSA Hash Truncation Mismatch: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
