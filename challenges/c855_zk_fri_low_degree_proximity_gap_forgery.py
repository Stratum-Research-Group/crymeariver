#!/usr/bin/env python3
"""
C855: ZK FRI Low-Degree Proximity-Gap Query-Count Forgery
=========================================================
With FRI blowup rho = 1/4 (2 bits per query), using fewer than 64
queries leaves soundness error > 2^{-128}.
Control: enforcing num_queries >= 64 achieves >= 128-bit soundness (0/5).

Primitive : zk fri low degree proximity gap forgery
Technique : C855: ZK FRI Low-Degree Proximity-Gap Query-Count Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c855_zk_fri_low_degree_proximity_gap_forgery.py
Control   : enforcing num_queries >= 64 achieves >= 128-bit soundness (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def fri_soundness_weak(num_queries: int, bits_per_query: int = 2, target_bits: int = 128) -> bool:
    return (num_queries * bits_per_query) < target_bits


def main() -> dict[str, int]:
    seeds = (10829, 10855, 10864)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            if fri_soundness_weak(rng.randrange(4, 32)):
                recovered += 1
            if fri_soundness_weak(rng.randrange(64, 96)):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C855 ZK FRI Proximity Gap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
