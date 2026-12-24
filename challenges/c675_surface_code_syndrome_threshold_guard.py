#!/usr/bin/env python3
"""
C675: Quantum Surface-Code Syndrome-Decoding Threshold Guard
============================================================
A distance-d surface code can only correct Pauli error weights
w <= floor((d - 1) / 2). When physical error weight exceeds this
threshold, logical miscorrection occurs.
Control: below-threshold error weights w <= (d - 1)//2 decode cleanly (0/5).

Primitive : surface code syndrome threshold guard
Technique : C675: Quantum Surface-Code Syndrome-Decoding Threshold Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c675_surface_code_syndrome_threshold_guard.py
Control   : below-threshold error weights w <= (d - 1)//2 decode cleanly (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def logical_error_occurs(error_weight: int, code_distance: int) -> bool:
    t_max = (code_distance - 1) // 2
    return error_weight > t_max


def main() -> dict[str, int]:
    rng = seeded_rng(10675)
    d = 7  # t_max = 3
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        w_above = rng.randrange(4, d + 1)
        if logical_error_occurs(w_above, d):
            recovered += 1

        w_below = rng.randrange(0, 4)
        if logical_error_occurs(w_below, d):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C675 Surface Code Syndrome Threshold: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
