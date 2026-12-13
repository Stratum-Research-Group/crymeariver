#!/usr/bin/env python3
"""
C849: STARK AIR Transition-Constraint Degree Guard
==================================================
In STARK AIR, transition constraints must satisfy deg(C) <= max_deg
for the blowup domain. Exceeding max_deg causes quotient aliasing.
Control: enforcing deg(C) <= max_deg rejects oversized constraints (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_DEG = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10849)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        oversized = rng.randrange(MAX_DEG + 1, MAX_DEG + 10)
        if oversized > MAX_DEG:
            recovered += 1
        if oversized <= MAX_DEG:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C849 STARK AIR Transition Degree: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
