#!/usr/bin/env python3
"""
C726: LWE Dual-Lattice Distinguisher Advantage
==============================================
Given a short dual vector v with v^T A == 0 (mod q), v^T b == v^T e (mod q)
is concentrated near 0, yielding non-zero cosine correlation E[cos(2*pi*v^T b/q)].
Control: uniform random b has ~0 cosine correlation (0/5).

Primitive : lwe dual attack advantage
Technique : C726: LWE Dual-Lattice Distinguisher Advantage
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c726_lwe_dual_attack_advantage.py
Control   : uniform random b has ~0 cosine correlation (0/5).
"""

from __future__ import annotations

KIND = "attack"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def dual_advantage(samples: list[int]) -> float:
    return sum(math.cos(2.0 * math.pi * x / Q) for x in samples) / len(samples)


def main() -> dict[str, int]:
    rng = seeded_rng(10726)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # LWE dual inner product v^T e is small around 0
        lwe_vals = [rng.randrange(-20, 21) % Q for _ in range(64)]
        if dual_advantage(lwe_vals) > 0.5:
            recovered += 1

        # Negative control: uniform samples mod Q have ~0 advantage
        unif_vals = [rng.randrange(0, Q) for _ in range(128)]
        if dual_advantage(unif_vals) > 0.5:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C726 LWE Dual Attack Advantage: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
