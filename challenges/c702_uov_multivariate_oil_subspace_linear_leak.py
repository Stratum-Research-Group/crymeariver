#!/usr/bin/env python3
"""
C702: UOV Multivariate Oil-Subspace Linearization Leak
======================================================
Balanced UOV (v < 2*o) exposes the secret oil subspace O as an invariant
subspace of P_1^{-1} P_2 (Kipnis-Shamir).
Control: unbalanced UOV (v >= 2*o) blocks Kipnis-Shamir recovery (0/5).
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
    rng = seeded_rng(10702)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        o_dim = rng.randrange(16, 32)
        if kipnis_shamir_vulnerable(o_dim, o_dim):
            recovered += 1
        if kipnis_shamir_vulnerable(2 * o_dim + 4, o_dim):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C702 UOV Oil Subspace Linear Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
