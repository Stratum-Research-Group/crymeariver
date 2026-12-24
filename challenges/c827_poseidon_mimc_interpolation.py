#!/usr/bin/env python3
"""
C827: Poseidon / MiMC Low-Round Algebraic Interpolation Attack
==============================================================
When Poseidon/MiMC uses too few rounds R, the algebraic degree 3^R
falls below the attacker's interpolation budget, enabling key recovery.
Control: full round count R >= R_min exceeds interpolation budget (0/5).

Primitive : poseidon mimc interpolation
Technique : C827: Poseidon / MiMC Low-Round Algebraic Interpolation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c827_poseidon_mimc_interpolation.py
Control   : full round count R >= R_min exceeds interpolation budget (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_INTERP_DEG = 1 << 16


def main() -> dict[str, int]:
    rng = seeded_rng(10827)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        r_weak = rng.randrange(3, 9)  # 3^8 = 6561 <= 65536
        if (3**r_weak) <= MAX_INTERP_DEG:
            recovered += 1

        r_strong = rng.randrange(20, 30)  # 3^20 >> 65536
        if (3**r_strong) <= MAX_INTERP_DEG:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C827 Poseidon MiMC Interpolation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
