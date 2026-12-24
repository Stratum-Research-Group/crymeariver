#!/usr/bin/env python3
"""
C891: Shamir (t, n) Threshold Boundary Reconstruction
=====================================================
In (2, 3)-Shamir secret sharing, 2 shares reconstruct f(0) via Lagrange
interpolation, whereas 1 share (t - 1) cannot reconstruct f(0).
Control: t - 1 shares fail to recover f(0) (0/5).

Primitive : shamir threshold boundary
Technique : C891: Shamir (t, n) Threshold Boundary Reconstruction
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c891_shamir_threshold_boundary.py
Control   : t - 1 shares fail to recover f(0) (0/5).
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
    rng = seeded_rng(10891)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        s1 = (a0 + a1 * 1) % Q
        s2 = (a0 + a1 * 2) % Q
        # 2 shares reconstruct a0 = 2*s1 - s2 (mod Q)
        if (2 * s1 - s2) % Q == a0:
            recovered += 1
        # 1 share (t - 1) cannot reconstruct a0
        if s1 == a0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C891 Shamir Threshold Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
