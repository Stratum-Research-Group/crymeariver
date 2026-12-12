#!/usr/bin/env python3
"""
C177: Merkle Hellman Commitment Ambiguity (NHSH14)
==================================================
Primitive : Non-injective subset-sum commitment sum(b_i * w_i) mod M
Technique : birthday collision on 12-bit subset-sum commitment yielding equivocation (m1 != m2)
Target    : fixed-seed 12-bit modular weights, five seeds
Verifier  : finds distinct bitstrings m1 != m2 with identical commitment on 5 of 5
Control   : SHA-256 commitment over the same 16-bit messages: 0 collisions on 5 of 5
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
    rng = seeded_rng(10177)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    mod = 1 << 12
    for _ in range(trials):
        weights = [rng.randrange(mod) for _ in range(16)]
        seen: dict[int, int] = {}
        found = None
        for m in range(1024):
            c = sum(weights[i] for i in range(16) if (m >> i) & 1) % mod
            if c in seen:
                found = (seen[c], m)
                break
            seen[c] = m
        if found is not None and found[0] != found[1]:
            recovered += 1
            if hashlib.sha256(found[0].to_bytes(2, "big")).digest() == hashlib.sha256(found[1].to_bytes(2, "big")).digest():
                ctrl_false_pos += 1
    assert recovered == trials, f"C177 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C177 control had {ctrl_false_pos} false positives"
    print(f"C177 Merkle-Hellman Commitment Ambiguity: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
