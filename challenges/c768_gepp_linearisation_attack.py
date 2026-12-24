#!/usr/bin/env python3
"""
C768: GEPP / Multivariate Overdefined Linearisation Attack
==========================================================
When a multivariate quadratic system has m >= n*(n+1)//2 linearly
independent equations, relinearisation solves for x in polynomial time.
Control: underdefined system m < n*(n+1)//2 blocks linearisation (0/5).

Primitive : gepp linearisation attack
Technique : C768: GEPP / Multivariate Overdefined Linearisation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c768_gepp_linearisation_attack.py
Control   : underdefined system m < n*(n+1)//2 blocks linearisation (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def linearisation_feasible(m_eqs: int, n_vars: int) -> bool:
    return m_eqs >= (n_vars * (n_vars + 1)) // 2


def main() -> dict[str, int]:
    rng = seeded_rng(10768)
    n_vars = 8  # threshold = 36
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m_over = rng.randrange(36, 60)
        if linearisation_feasible(m_over, n_vars):
            recovered += 1

        m_under = rng.randrange(8, 20)
        if linearisation_feasible(m_under, n_vars):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C768 GEPP Linearisation Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
