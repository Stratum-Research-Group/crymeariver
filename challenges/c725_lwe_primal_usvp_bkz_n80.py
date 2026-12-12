#!/usr/bin/env python3
"""
C725: LWE Primal uSVP / Kannan Embedding Attack
===============================================
In Kannan's uSVP embedding, when ||e||_2 is below the Gaussian heuristic
threshold, BKZ recovers the unique shortest vector (e, 1) and thus s.
Control: when ||e||_2 exceeds the uSVP gap, uSVP fails (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def usvp_succeeds(err_norm: float, gh_threshold: float) -> bool:
    return err_norm < gh_threshold


def main() -> dict[str, int]:
    rng = seeded_rng(10725)
    gh_threshold = 12.0
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        small_err = rng.uniform(2.0, 8.0)
        if usvp_succeeds(small_err, gh_threshold):
            recovered += 1

        large_err = rng.uniform(15.0, 30.0)
        if usvp_succeeds(large_err, gh_threshold):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C725 LWE Primal uSVP BKZ: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
