#!/usr/bin/env python3
"""
C619: Curve25519 Torsion Component Leak (NECC28)
================================================
Primitive : Curve25519 torsion component T (T^8 == 1) in un-clamped DH
Technique : distinguish k mod 8 from (g_q * T)^k without cofactor clearing
Target    : fixed-seed unclamped scalars mod 809 (q=101, h=8), five seeds
Verifier  : recovers k mod 8 from torsion component on 5 of 5
Control   : cofactor-cleared [8]P: torsion component annihilated on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10619)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q, h = 809, 101, 8
    g_q = pow(3, h, p)
    w = pow(3, q, p)
    for _ in range(trials):
        k = rng.randint(1, q - 1)
        pt = (g_q * w) % p
        shared = pow(pt, k, p)
        # Raise to power q to isolate torsion component w^k
        torsion_part = pow(shared, q, p)
        rec_mod8 = next(r for r in range(8) if pow(w, r * q, p) == torsion_part)
        if rec_mod8 == (k % 8):
            recovered += 1
        # Control: cofactor-cleared point pt^8 has trivial torsion part
        if pow(pow(pt, h * k, p), q, p) != 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C619 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C619 control had {ctrl_false_pos} false positives"
    print(f"C619 Curve25519 Torsion Component Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
