#!/usr/bin/env python3
"""
C751: Lattice Sieving (BDGL) Cost Model & BKZ Blocksize Gate
============================================================
Models BDGL lattice sieving cost 2^(0.292 * beta): when BKZ blocksize
beta is small (e.g. beta <= 50), sieving succeeds within a 2^20 budget.
Control: cryptographic blocksize beta >= 380 exceeds 2^110, blocking sieving (0/5).

Primitive : lattice sieving cost model
Technique : C751: Lattice Sieving (BDGL) Cost Model & BKZ Blocksize Gate
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c751_lattice_sieving_cost_model.py
Control   : cryptographic blocksize beta >= 380 exceeds 2^110, blocking sieving (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def sieve_within_budget(beta: int, log2_budget: float = 20.0) -> bool:
    return (0.292 * beta) <= log2_budget


def main() -> dict[str, int]:
    rng = seeded_rng(10751)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        weak_beta = rng.randrange(20, 50)
        if sieve_within_budget(weak_beta):
            recovered += 1

        strong_beta = rng.randrange(380, 450)
        if sieve_within_budget(strong_beta):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C751 Lattice Sieving Cost Model: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
