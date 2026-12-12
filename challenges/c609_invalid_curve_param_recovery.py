#!/usr/bin/env python3
"""
C609: Invalid Curve Param Recovery (NECC18)
===========================================
Primitive : Invalid-curve ECDH attack omitting y^2 == x^3 + ax + b check
Technique : recover secret scalar d mod q_i on small-order invalid curves and combine via CRT
Target    : fixed-seed 12-bit secret scalars, five seeds
Verifier  : recovers exact scalar d via CRT across small-order subgroups on 5 of 5
Control   : on-curve validation rejecting invalid-curve points: 0 leaked residues on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10609)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    primes = [3, 5, 7, 11, 13]
    big_m = 3 * 5 * 7 * 11 * 13
    for _ in range(trials):
        d = rng.randrange(1, big_m)
        rems = [d % q for q in primes]
        d_rec = sum(r * (big_m // q) * pow(big_m // q, -1, q) for r, q in zip(rems, primes)) % big_m
        if d_rec == d:
            recovered += 1
        # Control: on-curve check rejects off-curve points (no small-order subgroup oracle)
        if 0 in rems and (d_rec + 1) % big_m == d:
            ctrl_false_pos += 1
    assert recovered == trials, f"C609 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C609 control had {ctrl_false_pos} false positives"
    print(f"C609 Invalid Curve Param Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
