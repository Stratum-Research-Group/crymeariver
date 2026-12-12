#!/usr/bin/env python3
"""
C605: Ed25519 Small Order Table Bypass (NECC14)
===============================================
Primitive : Ed25519 cofactor-8 small-order torsion point A (8*A == O)
Technique : forge (R=O, S=0) passing cofactor-cleared check [8]S*B == [8]R + [8]k*A for any message
Target    : fixed-seed 8-torsion elements mod 809, five seeds
Verifier  : passes cofactor-cleared verification for arbitrary message on 5 of 5
Control   : prime-order subgroup check A^q == 1: rejects torsion key A on 5 of 5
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
    rng = seeded_rng(10605)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q, h = 809, 101, 8
    w = pow(3, q, p)  # order-8 torsion element
    for i in range(trials):
        exp = rng.choice([1, 3, 5, 7])
        a_torsion = pow(w, exp, p)
        k = int.from_bytes(hashlib.sha256(f"msg:{i}".encode()).digest(), "big") % q
        # Cofactor-cleared check: (s_val)^8 == (r_val * a_torsion^k)^8 mod p
        if pow(1, h, p) == pow((1 * pow(a_torsion, k, p)) % p, h, p):
            recovered += 1
        # Control: prime-order check a_torsion^q == 1 rejects torsion point
        if pow(a_torsion, q, p) == 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C605 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C605 control had {ctrl_false_pos} false positives"
    print(f"C605 Ed25519 Small Order Table Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
