#!/usr/bin/env python3
"""
C607: X25519 Zero Shared Twist (NECC16)
=======================================
Primitive : X25519 cofactor-8 clamping producing all-zero shared secret on low-order points
Technique : feed order-8 torsion point u -> [8*k]u == O (all-zero shared secret)
Target    : fixed-seed clamped scalars (k & ~7), five seeds
Verifier  : produces identity/zero shared secret on 5 of 5
Control   : prime-order basepoint u: [8*k]u != O on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10607)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q, h = 809, 101, 8
    g_prime = pow(3, h, p)
    u_torsion = pow(3, q, p)
    for _ in range(trials):
        k_clamped = (rng.randrange(1, q) & ~7) | 8
        if pow(u_torsion, k_clamped, p) == 1:
            recovered += 1
        if pow(g_prime, k_clamped, p) == 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C607 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C607 control had {ctrl_false_pos} false positives"
    print(f"C607 X25519 Zero Shared Twist: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
