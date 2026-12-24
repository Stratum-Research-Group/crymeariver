#!/usr/bin/env python3
"""
C899: Shamir Degenerate Zero-Slope (a_1 == 0) Polynomial
========================================================
If a (2, n)-Shamir dealer sets a_1 = 0, every share equals the secret
a_0 directly, allowing 1-share recovery.
Control: non-zero random a_1 hides a_0 from 1 share (0/5).

Primitive : shamir degenerate zero slope
Technique : C899: Shamir Degenerate Zero-Slope (a_1 == 0) Polynomial
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c899_shamir_degenerate_zero_slope.py
Control   : non-zero random a_1 hides a_0 from 1 share (0/5).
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
    rng = seeded_rng(10899)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(1, Q)
        # Degenerate a1 = 0: share_1 == a0
        s1_zero = (a0 + 0 * 1) % Q
        if s1_zero == a0:
            recovered += 1

        # Non-zero a1: share_1 != a0
        a1 = rng.randrange(1, Q)
        s1_nonzero = (a0 + a1 * 1) % Q
        if s1_nonzero == a0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C899 Shamir Zero Slope: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
