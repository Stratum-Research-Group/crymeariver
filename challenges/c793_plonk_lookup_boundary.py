#!/usr/bin/env python3
"""
C793: Plookup / PLONK Lookup Grand-Product Z(1) == 1 Boundary Omission
======================================================================
Omitting L_1(X) * (Z(X) - 1) == 0 in Plookup lets a malicious prover
set Z(X) = 0 everywhere, bypassing lookup-table membership.
Control: enforcing Z(1) == 1 rejects Z(X) = 0 (0/5).

Primitive : plonk lookup boundary
Technique : C793: Plookup / PLONK Lookup Grand-Product Z(1) == 1 Boundary Omission
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c793_plonk_lookup_boundary.py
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
    rng = seeded_rng(10793)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        num = rng.randrange(2, Q)
        den = rng.randrange(2, Q)
        if _plonk_step(0, 0, num, den):
            recovered += 1
        if _plonk_step(1, 0, num, den):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C793 PLONK Lookup Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
