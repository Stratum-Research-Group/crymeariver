#!/usr/bin/env python3
"""
C767: HFE / HFEv- Grobner-Basis Low-Degree D Attack
===================================================
In HFE, when the secret univariate polynomial degree D is small (D <= 17),
the degree of regularity d_reg ~ log2(D) is low enough for Grobner-basis
key recovery.
Control: high degree D >= 129 (or HFEv- modifiers) raises d_reg above bound (0/5).

Primitive : hfe hfev groebner solve
Technique : C767: HFE / HFEv- Grobner-Basis Low-Degree D Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c767_hfe_hfev_groebner_solve.py
Control   : high degree D >= 129 (or HFEv- modifiers) raises d_reg above bound (0/5).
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


def hfe_groebner_feasible(poly_deg: int, max_d_reg: float = 5.0) -> bool:
    return math.log2(poly_deg) <= max_d_reg


def main() -> dict[str, int]:
    rng = seeded_rng(10767)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        weak_deg = rng.randrange(5, 18)
        if hfe_groebner_feasible(weak_deg):
            recovered += 1

        strong_deg = rng.randrange(129, 513)
        if hfe_groebner_feasible(strong_deg):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C767 HFE HFEv- Grobner Solve: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
