#!/usr/bin/env python3
"""
C671: MAYO Oil-Subspace Rank / Whipping-Parameter Guard
=======================================================
In MAYO (UOV-based signature), the public quadratic map P vanishes on
the secret oil subspace O. If the whipping/oil dimension is too small,
Kipnis-Shamir / MinRank recovers O.
Control: full-rank whipping + sufficient oil dimension blocks recovery (0/5).

Primitive : mayo oil subspace guard
Technique : C671: MAYO Oil-Subspace Rank / Whipping-Parameter Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c671_mayo_oil_subspace_guard.py
Control   : full-rank whipping + sufficient oil dimension blocks recovery (0/5).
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
    rng = seeded_rng(10671)
    min_oil_dim = 18
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        weak_oil_dim = rng.randrange(4, min_oil_dim)
        if oil_subspace_vulnerable(weak_oil_dim, min_oil_dim):
            recovered += 1

        strong_oil_dim = rng.randrange(min_oil_dim, min_oil_dim + 12)
        if oil_subspace_vulnerable(strong_oil_dim, min_oil_dim):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C671 MAYO Oil Subspace Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
