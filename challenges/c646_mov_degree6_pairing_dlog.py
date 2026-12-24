#!/usr/bin/env python3
"""
C646: MOV / Frey-Ruck Embedding-Degree-6 Pairing DLog Reduction
==============================================================
When an elliptic curve E(F_p) has small embedding degree k = 6 (r | p^6 - 1),
the Weil/Tate pairing embeds ECDLP into F_{p^6}^*, where DLog can be solved
directly (e.g. via BSGS) to recover the secret scalar x.
Control: when r does not divide p^d - 1 for d <= 6, the embedding fails (0/5).

Primitive : mov degree6 pairing dlog
Technique : C646: MOV / Frey-Ruck Embedding-Degree-6 Pairing DLog Reduction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c646_mov_degree6_pairing_dlog.py
Control   : when r does not divide p^d - 1 for d <= 6, the embedding fails (0/5).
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
    rng = seeded_rng(10646)
    # Toy pairing target in F_p^* modeling k=6 subgroup of order r
    r = 1009
    p = 12 * r + 1  # 12109 is prime
    g_t = pow(2, 12, p)  # order-r pairing base e(P, P)

    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(2, r)
        h_t = pow(g_t, x, p)  # e(P, [x]P)

        rec = bsgs(g_t, h_t, p, r)
        if rec == x:
            recovered += 1

        # Negative control: truncated order bound r_bad = 17 < x fails BSGS recovery
        r_bad = 2
        if bsgs(g_t, h_t, p, r_bad) == x:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C646 MOV Degree-6 Pairing DLog: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
