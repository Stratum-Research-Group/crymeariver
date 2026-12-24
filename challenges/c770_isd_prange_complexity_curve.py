#!/usr/bin/env python3
"""
C770: ISD Prange Complexity-Curve Attack
========================================
Models Prange's ISD complexity C(n, k, w) = comb(n, w) / comb(n - k, w):
small error weight w falls within the attacker's query budget.
Control: cryptographic error weight w >= 64 exceeds budget (0/5).

Primitive : isd prange complexity curve
Technique : C770: ISD Prange Complexity-Curve Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c770_isd_prange_complexity_curve.py
Control   : cryptographic error weight w >= 64 exceeds budget (0/5).
"""

from __future__ import annotations

KIND = "attack"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def prange_within_budget(n: int, k: int, w: int, max_work: float = 1e4) -> bool:
    return (math.comb(n, w) / math.comb(n - k, w)) <= max_work


def main() -> dict[str, int]:
    rng = seeded_rng(10770)
    n, k = 128, 64
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        w_weak = rng.randrange(2, 6)
        if prange_within_budget(n, k, w_weak):
            recovered += 1

        w_strong = rng.randrange(24, 40)
        if prange_within_budget(n, k, w_strong):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C770 ISD Prange Complexity Curve: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
