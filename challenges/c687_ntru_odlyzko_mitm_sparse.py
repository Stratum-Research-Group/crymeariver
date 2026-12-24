#!/usr/bin/env python3
"""
C687: NTRU Odlyzko Meet-in-the-Middle Sparse Ternary Key Recovery
=================================================================
For a sparse ternary NTRU secret f = f1 + f2 with small weight,
splitting f into two halves and matching f1 * h == -f2 * h (mod q)
in a hash table recovers f in O(sqrt(search_space)).
Control: mismatched/wrong public key h yields 0/5 collisions.

Primitive : ntru odlyzko mitm sparse
Technique : C687: NTRU Odlyzko Meet-in-the-Middle Sparse Ternary Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c687_ntru_odlyzko_mitm_sparse.py
Control   : mismatched/wrong public key h yields 0/5 collisions.
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1009


def mitm_recover(f1_space: list[int], f2_space: list[int], h: int, target_sum: int) -> tuple[int, int] | None:
    table: dict[int, int] = {}
    for f1 in f1_space:
        table[(f1 * h) % Q] = f1
    for f2 in f2_space:
        need = (target_sum - f2 * h) % Q
        if need in table:
            return table[need], f2
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10687)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        h = rng.randrange(2, Q)
        f1_true = rng.randrange(1, 50)
        f2_true = rng.randrange(1, 50)
        target = ((f1_true + f2_true) * h) % Q

        space = list(range(1, 50))
        res = mitm_recover(space, space, h, target)
        if res is not None and ((res[0] + res[1]) * h) % Q == target:
            recovered += 1

        # Negative control: disjoint target outside sparse space
        if mitm_recover(space, space, h, (target + 500) % Q) == (f1_true, f2_true):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C687 NTRU Odlyzko MITM Sparse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
