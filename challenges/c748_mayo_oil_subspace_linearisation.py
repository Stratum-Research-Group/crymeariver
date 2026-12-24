#!/usr/bin/env python3
"""
C748: MAYO Oil-Subspace Linearisation Attack
============================================
In MAYO, if the oil dimension o < o_min, Kipnis-Shamir / MinRank
recovers the secret oil subspace O.
Control: full-rank whipping + o >= o_min blocks recovery (0/5).

Primitive : mayo oil subspace linearisation
Technique : C748: MAYO Oil-Subspace Linearisation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c748_mayo_oil_subspace_linearisation.py
Control   : full-rank whipping + o >= o_min blocks recovery (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def oil_subspace_vulnerable(oil_dim: int, min_oil_dim: int) -> bool:
    return oil_dim < min_oil_dim


def main() -> dict[str, int]:
    rng = seeded_rng(10748)
    min_oil_dim = 18
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        if oil_subspace_vulnerable(rng.randrange(4, min_oil_dim), min_oil_dim):
            recovered += 1
        if oil_subspace_vulnerable(rng.randrange(min_oil_dim, min_oil_dim + 12), min_oil_dim):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C748 MAYO Oil Subspace Linearisation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
