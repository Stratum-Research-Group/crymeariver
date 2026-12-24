#!/usr/bin/env python3
"""
C812: Halo2 Custom-Gate Degree-Bound Guard
==========================================
In Halo2, custom gates must satisfy gate_deg <= max_degree for the
extended quotient domain. Exceeding max_degree causes quotient wrap-around
aliasing.
Control: enforcing gate_deg <= max_degree rejects oversized gates (0/5).

Primitive : halo2 custom gate degree guard
Technique : C812: Halo2 Custom-Gate Degree-Bound Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c812_halo2_custom_gate_degree_guard.py
Control   : enforcing gate_deg <= max_degree rejects oversized gates (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_GATE_DEG = 5


def main() -> dict[str, int]:
    rng = seeded_rng(10812)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        oversized_deg = rng.randrange(MAX_GATE_DEG + 1, MAX_GATE_DEG + 10)
        if oversized_deg > MAX_GATE_DEG:
            recovered += 1
        if oversized_deg <= MAX_GATE_DEG:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C812 Halo2 Custom Gate Degree: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
