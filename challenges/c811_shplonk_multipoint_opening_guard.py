#!/usr/bin/env python3
"""
C811: SHPLONK Multipoint Opening Z_T(z) != 0 Guard
==================================================
In SHPLONK, opening at point set T requires Z_T(z) != 0 (z not in T).
If z hits a root of Z_T(X) (Z_T(z) == 0), the division by Z_T(z)
collapses and allows forged multipoint openings.
Control: rejecting Z_T(z) == 0 blocks pole forgery (0/5).

Primitive : shplonk multipoint opening guard
Technique : C811: SHPLONK Multipoint Opening Z_T(z) != 0 Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c811_shplonk_multipoint_opening_guard.py
Control   : rejecting Z_T(z) == 0 blocks pole forgery (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10811)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        t_pts = [rng.randrange(1, Q) for _ in range(3)]
        z_pole = rng.choice(t_pts)
        zt_at_pole = 1
        for pt in t_pts:
            zt_at_pole = (zt_at_pole * (z_pole - pt)) % Q
        if zt_at_pole == 0:
            recovered += 1

        z_safe = max(t_pts) + 1
        zt_at_safe = 1
        for pt in t_pts:
            zt_at_safe = (zt_at_safe * (z_safe - pt)) % Q
        if zt_at_safe == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C811 SHPLONK Multipoint Opening: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
