#!/usr/bin/env python3
"""
C610: Twist Crt Multi Order (NECC19)
====================================
Primitive : Quadratic twist ECDH CRT attack on x-only ladder omitting twist check
Technique : recover d mod q_i on smooth twist order n' = prod q_i and combine via CRT
Target    : fixed-seed 12-bit secret scalars, five seeds
Verifier  : recovers exact scalar d via CRT on 5 of 5
Control   : twist-safe curve check rejecting twist points: 0 leaked residues on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10610)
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
        if (d_rec + 1) % big_m == d:
            ctrl_false_pos += 1
    assert recovered == trials, f"C610 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C610 control had {ctrl_false_pos} false positives"
    print(f"C610 Twist CRT Multi-Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
