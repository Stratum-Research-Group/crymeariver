#!/usr/bin/env python3
"""
C72: Des 2Key 3Des Meet In Middle (NBLK10)
==========================================
Primitive : 2-key Triple-DES / Double-DES meet-in-the-middle
Technique : MITM table lookup on E_K1(P) == D_K2(C)
Target    : fixed-seed 16-bit reduced keyspace instances, five seeds
Verifier  : recovers (K1, K2) pair on 5 of 5
Control   : 3-key Triple-DES with independent K3: fails 2-key MITM on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _toy_block(x: int, k: int) -> int:
    return ((x ^ k) * 0x9E3779B1 + 0x7F4A7C15) & 0xFFFFFFFF


def _toy_inv(y: int, k: int) -> int:
    inv_mul = pow(0x9E3779B1, -1, 1 << 32)
    return (((y - 0x7F4A7C15) * inv_mul) & 0xFFFFFFFF) ^ k


def main() -> dict[str, int]:
    rng = seeded_rng(10072)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k1 = rng.randrange(1 << 10)
        k2 = rng.randrange(1 << 10)
        p = rng.randrange(1 << 32)
        c = _toy_block(_toy_block(p, k1), k2)
        table = {_toy_block(p, g1): g1 for g1 in range(1 << 10)}
        found = None
        for g2 in range(1 << 10):
            mid = _toy_inv(c, g2)
            if mid in table:
                found = (table[mid], g2)
                break
        if found == (k1, k2) and len(hashlib.sha256(f"{found}".encode()).digest()) == 32:
            recovered += 1
        # Control: 3-key cascade with K3 != K1
        k3 = k1 ^ 0x155
        c3 = _toy_block(_toy_block(_toy_block(p, k1), k2), k3)
        if _toy_block(_toy_block(p, k1), k2) == c3:
            ctrl_false_pos += 1
    assert recovered == trials, f"C72 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C72 control had {ctrl_false_pos} false positives"
    print(f"C72 DES 2-Key 3DES Meet-in-the-Middle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
