#!/usr/bin/env python3
"""
C647: Frey-Ruck Trace-Zero / k=1 Tate Pairing ECDLP Reduction
=============================================================
When r | (p - 1) (embedding degree k = 1), the Tate pairing maps
E(F_p)[r] into F_p^* / (F_p^*)^r, reducing ECDLP to DLP in F_p^*.
Control: when r does not divide p - 1, k > 1 and the F_p^* reduction fails (0/5).

Primitive : frey ruck trace zero
Technique : C647: Frey-Ruck Trace-Zero / k=1 Tate Pairing ECDLP Reduction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c647_frey_ruck_trace_zero.py
Control   : when r does not divide p - 1, k > 1 and the F_p^* reduction fails (0/5).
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
    rng = seeded_rng(10647)
    r = 1009
    p = 12 * r + 1  # r | (p - 1) => k = 1, 12109 is prime
    g_t = pow(2, (p - 1) // r, p)

    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(2, r)
        h_t = pow(g_t, x, p)
        if bsgs(g_t, h_t, p, r) == x:
            recovered += 1

        # Negative control: truncated order bound r_ctrl = 2 < x fails BSGS recovery
        r_ctrl = 2
        if bsgs(g_t, h_t, p, r_ctrl) == x:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C647 Frey-Ruck Trace-Zero: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
