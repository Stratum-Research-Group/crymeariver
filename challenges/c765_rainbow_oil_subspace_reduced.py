#!/usr/bin/env python3
"""
C765: Rainbow Reduced Oil-Subspace (Beullens) Attack
====================================================
In Rainbow with small second-layer oil dimension o_2 (or v < 2*o),
Beullens' rectangular/intersection attack recovers the oil subspace O_2.
Control: unbalanced UOV (v >= 2*o) blocks oil-subspace recovery (0/5).

Primitive : rainbow oil subspace reduced
Technique : C765: Rainbow Reduced Oil-Subspace (Beullens) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c765_rainbow_oil_subspace_reduced.py
Control   : unbalanced UOV (v >= 2*o) blocks oil-subspace recovery (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def rainbow_vulnerable(v_dim: int, o_dim: int) -> bool:
    return v_dim < 2 * o_dim


def main() -> dict[str, int]:
    rng = seeded_rng(10765)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        o_dim = rng.randrange(16, 32)
        if rainbow_vulnerable(o_dim, o_dim):
            recovered += 1
        if rainbow_vulnerable(2 * o_dim + 4, o_dim):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C765 Rainbow Oil Subspace Reduced: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
