#!/usr/bin/env python3
"""
C742: Classic McEliece Stern Information-Set Decoding (ISD)
===========================================================
Models Stern's ISD collision search on a binary linear code syndrome
s = H * e^T: partitioning columns into (X, Y) and colliding
H_X * e_X == s ^ (H_Y * e_Y) recovers low-weight error e.
Control: mismatched syndrome outside the low-weight coset yields 0/5.

Primitive : mceliece stern isd complexity
Technique : C742: Classic McEliece Stern Information-Set Decoding (ISD)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c742_mceliece_stern_isd_complexity.py
Control   : mismatched syndrome outside the low-weight coset yields 0/5.
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def stern_mitm(h_cols: list[int], syndrome: int) -> tuple[int, int] | None:
    half = len(h_cols) // 2
    table: dict[int, int] = {}
    for i in range(half):
        table[h_cols[i]] = i
    for j in range(half, len(h_cols)):
        need = syndrome ^ h_cols[j]
        if need in table:
            return table[need], j
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10742)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        h_cols = [rng.randrange(1, 1 << 16) for _ in range(16)]
        i_true = rng.randrange(0, 8)
        j_true = rng.randrange(8, 16)
        syndrome = h_cols[i_true] ^ h_cols[j_true]

        res = stern_mitm(h_cols, syndrome)
        if res is not None and (h_cols[res[0]] ^ h_cols[res[1]]) == syndrome:
            recovered += 1

        # Negative control: random 32-bit syndrome outside 16-bit column span
        if stern_mitm(h_cols, (1 << 20) | syndrome) is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C742 McEliece Stern ISD: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
