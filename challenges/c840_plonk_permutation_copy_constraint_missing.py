#!/usr/bin/env python3
"""
C840: PLONK Permutation Copy-Constraint Z(1) == 1 Omission
==========================================================
Omitting L_1(X) * (Z(X) - 1) == 0 in PLONK lets a malicious prover
set Z(X) = 0 everywhere, bypassing copy constraints.
Control: enforcing Z(1) == 1 rejects Z(X) = 0 (0/5).

Primitive : plonk permutation copy constraint missing
Technique : C840: PLONK Permutation Copy-Constraint Z(1) == 1 Omission
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c840_plonk_permutation_copy_constraint_missing.py
Control   : enforcing Z(1) == 1 rejects Z(X) = 0 (0/5).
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


def _plonk_step(z0: int, z1: int, num: int, den: int) -> bool:
    return (z1 * den) % Q == (z0 * num) % Q


def main() -> dict[str, int]:
    seeds = (10840, 10860)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            num = rng.randrange(2, Q)
            den = rng.randrange(2, Q)
            if _plonk_step(0, 0, num, den):
                recovered += 1
            if _plonk_step(1, 0, num, den):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C840 PLONK Copy Constraint Missing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
