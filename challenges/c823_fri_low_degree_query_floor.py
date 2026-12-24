#!/usr/bin/env python3
"""
C823: FRI Low-Degree Query-Count Floor Guard
============================================
With FRI blowup rho = 1/4 (2 bits per query), using fewer than 64
queries leaves soundness error > 2^{-128}.
Control: enforcing num_queries >= 64 achieves >= 128-bit soundness (0/5).

Primitive : fri low degree query floor
Technique : C823: FRI Low-Degree Query-Count Floor Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c823_fri_low_degree_query_floor.py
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
    rng = seeded_rng(10823)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_weak = rng.randrange(4, 32)
        if fri_soundness_weak(q_weak):
            recovered += 1

        q_strong = rng.randrange(64, 96)
        if fri_soundness_weak(q_strong):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C823 FRI Low-Degree Query Floor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
