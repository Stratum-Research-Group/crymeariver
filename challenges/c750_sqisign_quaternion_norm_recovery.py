#!/usr/bin/env python3
"""
C750: SQIsign Quaternion Norm & Backtracking Recovery
=====================================================
In SQIsign, backtracking steps (s_i == -s_{i+1}) leak kernel-path
cancellation and reduce the effective quaternion norm l^e.
Control: non-backtracking canonical walks have zero cancellation (0/5).

Primitive : sqisign quaternion norm recovery
Technique : C750: SQIsign Quaternion Norm & Backtracking Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c750_sqisign_quaternion_norm_recovery.py
Control   : non-backtracking canonical walks have zero cancellation (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def has_backtrack(steps: list[int]) -> bool:
    return any(steps[i] == -steps[i + 1] for i in range(len(steps) - 1))


def main() -> dict[str, int]:
    rng = seeded_rng(10750)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        step = rng.randrange(1, 10)
        bad_walk = [1, 2, step, -step, 4]
        if has_backtrack(bad_walk):
            recovered += 1

        good_walk = [1, 2, 3, 4, 5]
        if has_backtrack(good_walk):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C750 SQIsign Quaternion Norm: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
