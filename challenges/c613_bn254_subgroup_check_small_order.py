#!/usr/bin/env python3
"""
C613: Bn254 Subgroup Check Small Order (NECC22)
===============================================
Primitive : BN254-like cofactor-h subgroup check omission
Technique : inject small-order torsion element w (w^h == 1, w^q != 1) passing cofactor-cleared check
Target    : fixed-seed torsion elements mod 809 (q=101, h=8), five seeds
Verifier  : passes cofactor-cleared check while failing prime-order check on 5 of 5
Control   : prime-order subgroup element g_q: passes both checks on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10613)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q, h = 809, 101, 8
    g_q = pow(3, h, p)
    w = pow(3, q, p)
    for _ in range(trials):
        t = pow(w, rng.choice([1, 3, 5, 7]), p)
        if pow(t, h, p) == 1 and pow(t, q, p) != 1:
            recovered += 1
        elem_q = pow(g_q, rng.randint(1, q - 1), p)
        if pow(elem_q, q, p) != 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C613 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C613 control had {ctrl_false_pos} false positives"
    print(f"C613 BN254 Subgroup Check Small Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
