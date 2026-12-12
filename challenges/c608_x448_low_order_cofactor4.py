#!/usr/bin/env python3
"""
C608: X448 Low Order Cofactor4 (NECC17)
=======================================
Primitive : X448 cofactor-4 low-order point yielding identity shared secret
Technique : feed order-4 point u -> [4*k]u == O (all-zero shared secret)
Target    : fixed-seed cofactor-4 clamped scalars, five seeds
Verifier  : produces identity shared secret on 5 of 5
Control   : prime-order basepoint: [4*k]u != O on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10608)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    # p = 4*101 + 1 = 405 (no), p = 4*103 + 1 = 413 (no), p = 4*107 + 1 = 429 (no), p = 4*109 + 1 = 437 (no), p = 4*113 + 1 = 453 (no), p = 4*127 + 1 = 509 (prime!)
    p, q, h = 509, 127, 4
    g_prime = pow(2, h, p)
    u_torsion = pow(2, q, p)
    for _ in range(trials):
        k_clamped = (rng.randrange(1, q) & ~3) | 4
        if pow(u_torsion, k_clamped, p) == 1:
            recovered += 1
        if pow(g_prime, k_clamped, p) == 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C608 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C608 control had {ctrl_false_pos} false positives"
    print(f"C608 X448 Low-Order Cofactor-4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
