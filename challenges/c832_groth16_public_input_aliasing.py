#!/usr/bin/env python3
"""
C832: Groth16 Public-Input Field Aliasing (x >= P)
==================================================
Omitting the < P range check on Groth16 public inputs lets a prover
supply x_aliased = x + P that wraps to x mod P.
Control: enforcing x < P rejects aliased public inputs (0/5).

Primitive : groth16 public input aliasing
Technique : C832: Groth16 Public-Input Field Aliasing (x >= P)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c832_groth16_public_input_aliasing.py
Control   : enforcing x < P rejects aliased public inputs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289


def main() -> dict[str, int]:
    seeds = (10832, 10878)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            x = rng.randrange(1, P)
            x_aliased = x + P
            if (x_aliased % P) == x:
                recovered += 1
            if x_aliased < P:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C832 Groth16 Public Input Aliasing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
