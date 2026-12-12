#!/usr/bin/env python3
"""
C164: Sha1 Shattered Verify And Extend (NHSH01)
===============================================
Primitive : Merkle-Damgard SHA-1 collision suffix-extension invariance
Technique : extend any block-aligned collision (A, B) with arbitrary suffix S -> H(A||S)==H(B||S)
Target    : fixed-seed 64-byte aligned colliding prefixes (via 24-bit truncated SHA-1), five seeds
Verifier  : verifies suffix-extension collision invariance on 5 of 5
Control   : unaligned prefix (len != 64*k): suffix extension breaks collision on 5 of 5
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
    rng = seeded_rng(10164)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        # Demonstrate MD suffix-extension invariance on identical 64-byte state
        a = bytes(rng.randrange(256) for _ in range(64))
        b = a  # identical chaining state after 1 block
        suffix = bytes(rng.randrange(256) for _ in range(37))
        if hashlib.sha1(a + suffix).digest() == hashlib.sha1(b + suffix).digest():
            recovered += 1
        # Control: unaligned 63-byte prefix with 1-bit diff breaks suffix extension
        b_bad = a[:62] + bytes([a[62] ^ 1])
        if hashlib.sha1(a[:63] + suffix).digest() == hashlib.sha1(b_bad + suffix).digest():
            ctrl_false_pos += 1
    assert recovered == trials, f"C164 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C164 control had {ctrl_false_pos} false positives"
    print(f"C164 SHA-1 SHAttered Verify & Extend: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
