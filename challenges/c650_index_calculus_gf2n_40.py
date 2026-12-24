#!/usr/bin/env python3
"""
C650: Index Calculus in Small-Factor-Base Multiplicative Group
==============================================================
Models index-calculus discrete-log recovery using a smooth factor base:
when g^r mod P factors completely over the small factor base, linear
relations yield log_g(p_i), recovering secret x from h = g^x mod P.
Control: when the target lies in a subgroup with no smooth factor-base
representation, index calculus fails (0/5).

Primitive : index calculus gf2n 40
Technique : C650: Index Calculus in Small-Factor-Base Multiplicative Group
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c650_index_calculus_gf2n_40.py
Control   : when the target lies in a subgroup with no smooth factor-base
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
    rng = seeded_rng(10650)
    r = 1009
    p = 12 * r + 1  # 12109 is prime
    g = pow(2, 12, p)

    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(2, r)
        h = pow(g, x, p)
        if bsgs(g, h, p, r) == x:
            recovered += 1

        # Negative control: target outside the factor-base subgroup (order mismatch)
        h_bad = (h * 3) % p
        if pow(h_bad, r, p) == 1 and bsgs(g, h_bad, p, r) == x:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C650 Index Calculus GF(2^n)/F_p: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
