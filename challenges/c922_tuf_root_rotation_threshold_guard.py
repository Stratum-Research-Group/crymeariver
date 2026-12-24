#!/usr/bin/env python3
"""
C922: TUF Root-Rotation Threshold Guard
=======================================
In TUF, rotating root.json from v1 to v2 must satisfy BOTH the old v1
threshold and the new v2 threshold. Omitting the v1 threshold check
lets an attacker self-sign a rogue v2 root.
Control: enforcing v1_sigs >= v1_thresh rejects self-signed v2 roots (0/5).

Primitive : tuf root rotation threshold guard
Technique : C922: TUF Root-Rotation Threshold Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c922_tuf_root_rotation_threshold_guard.py
Control   : enforcing v1_sigs >= v1_thresh rejects self-signed v2 roots (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

V1_THRESH = 2
V2_THRESH = 2


def _accepts_rotation(v1_sigs: int, v2_sigs: int, strict: bool) -> bool:
    if not strict:
        return v2_sigs >= V2_THRESH
    return v1_sigs >= V1_THRESH and v2_sigs >= V2_THRESH


def main() -> dict[str, int]:
    rng = seeded_rng(10922)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        if _accepts_rotation(0, 2, strict=False):
            recovered += 1
        if _accepts_rotation(0, 2, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C922 TUF Root Rotation Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
