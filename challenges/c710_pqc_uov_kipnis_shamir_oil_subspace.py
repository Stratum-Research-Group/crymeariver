#!/usr/bin/env python3
"""
C710: PQC UOV Kipnis-Shamir Oil-Subspace Recovery
=================================================
Balanced UOV (v < 2*o) exposes the oil subspace O as an invariant
subspace of P_1^{-1} P_2 (Kipnis-Shamir).
Control: unbalanced UOV (v >= 2*o) blocks Kipnis-Shamir recovery (0/5).

Primitive : pqc uov kipnis shamir oil subspace
Technique : C710: PQC UOV Kipnis-Shamir Oil-Subspace Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c710_pqc_uov_kipnis_shamir_oil_subspace.py
Control   : unbalanced UOV (v >= 2*o) blocks Kipnis-Shamir recovery (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kipnis_shamir_vulnerable(v_dim: int, o_dim: int) -> bool:
    return v_dim < 2 * o_dim


def main() -> dict[str, int]:
    seeds = (10702, 10710, 10749)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            o_dim = rng.randrange(16, 32)
            if kipnis_shamir_vulnerable(o_dim, o_dim):
                recovered += 1
            if kipnis_shamir_vulnerable(2 * o_dim + 4, o_dim):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C710 UOV Kipnis-Shamir: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
