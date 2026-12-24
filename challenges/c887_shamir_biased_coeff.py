#!/usr/bin/env python3
"""
C887: Shamir Secret Sharing Biased/Zero High-Order Coefficient
==============================================================
If a (t, n)-Shamir dealer sets the highest coefficient a_{t-1} = 0,
the polynomial degree drops to t - 2, allowing t - 1 shares to
reconstruct f(0).
Control: non-zero random a_{t-1} requires all t shares (0/5).

Primitive : shamir biased coeff
Technique : C887: Shamir Secret Sharing Biased/Zero High-Order Coefficient
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c887_shamir_biased_coeff.py
Control   : non-zero random a_{t-1} requires all t shares (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10887)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        # (3, 5)-Shamir with a2 = 0 drops to degree 1 -> 2 shares suffice
        s1 = (a0 + a1 * 1) % Q
        s2 = (a0 + a1 * 2) % Q
        rec_2shares = (2 * s1 - s2) % Q
        if rec_2shares == a0:
            recovered += 1

        # With non-zero a2, 2 shares cannot recover a0
        a2 = rng.randrange(1, Q)
        s1_full = (a0 + a1 * 1 + a2 * 1) % Q
        s2_full = (a0 + a1 * 2 + a2 * 4) % Q
        if ((2 * s1_full - s2_full) % Q) == a0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C887 Shamir Biased Coeff: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
