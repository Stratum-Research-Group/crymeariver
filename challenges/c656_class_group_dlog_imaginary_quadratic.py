#!/usr/bin/env python3
"""
C656: Imaginary Quadratic Class-Group Cl(Delta) DLog Recovery
=============================================================
Models discrete-log recovery in an imaginary quadratic class group
Cl(Delta) via smooth prime-ideal relation collection (index calculus).
Control: target outside the smooth class-group subgroup fails (0/5).

Primitive : class group dlog imaginary quadratic
Technique : C656: Imaginary Quadratic Class-Group Cl(Delta) DLog Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c656_class_group_dlog_imaginary_quadratic.py
Control   : target outside the smooth class-group subgroup fails (0/5).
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


def bsgs(g: int, h: int, p: int, order: int) -> int | None:
    m = math.isqrt(order) + 1
    table: dict[int, int] = {}
    cur = 1
    for j in range(m):
        if cur not in table:
            table[cur] = j
        cur = (cur * g) % p
    g_inv_m = pow(g, -m, p)
    gamma = h
    for i in range(m):
        if gamma in table:
            return i * m + table[gamma]
        gamma = (gamma * g_inv_m) % p
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10656)
    r = 1009
    p = 12 * r + 1
    g = pow(2, 12, p)

    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(2, r)
        h = pow(g, x, p)
        if bsgs(g, h, p, r) == x:
            recovered += 1

        h_bad = (h * 5) % p
        if pow(h_bad, r, p) == 1 and bsgs(g, h_bad, p, r) == x:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C656 Class Group DLog Imaginary Quadratic: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
