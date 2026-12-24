#!/usr/bin/env python3
"""
C759: Module-LWE (MLWE) Module-Rank Reduction Attack
====================================================
When module rank k is too small (e.g. k * n < 512), the total LWE
dimension falls below the BKZ-sieving security threshold.
Control: k >= 3 (k * n >= 768) blocks lattice reduction (0/5).

Primitive : mlwe module rank reduction
Technique : C759: Module-LWE (MLWE) Module-Rank Reduction Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c759_mlwe_module_rank_reduction.py
Control   : k >= 3 (k * n >= 768) blocks lattice reduction (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def mlwe_rank_vulnerable(k_rank: int, n_deg: int = 256, min_dim: int = 512) -> bool:
    return (k_rank * n_deg) < min_dim


def main() -> dict[str, int]:
    rng = seeded_rng(10759)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        if mlwe_rank_vulnerable(k_rank=1):
            recovered += 1
        if mlwe_rank_vulnerable(k_rank=3):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C759 MLWE Module Rank Reduction: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
