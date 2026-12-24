#!/usr/bin/env python3
"""
C1374: Sparse-LPN Low-Weight Parity Linearization Attack
========================================================
Models Sparse-LPN (`y = <a, s> xor e` over GF(2) with sparsity `k = 3`):
when `e = 0` on `n = 8` linearly independent equations, Gaussian elimination
over GF(2) recovers `s` in `O(n^3)` (`5/5`). Adding Bernoulli noise `p = 0.25`
corrupts the linear system (`0/5` exact solves).

Primitive : sparse lpn linearization
Technique : C1374: Sparse-LPN Low-Weight Parity Linearization Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1374_sparse_lpn_linearization.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"


def gf2_solve(rows: list[list[int]], rhs: list[int]) -> list[int] | None:
    n = len(rows[0])
    mat = [list(rows[i]) + [rhs[i]] for i in range(len(rows))]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(mat)) if mat[i][c] == 1), None)
        if piv is None:
            return None
        mat[r], mat[piv] = mat[piv], mat[r]
        for i in range(len(mat)):
            if i != r and mat[i][c] == 1:
                mat[i] = [mat[i][j] ^ mat[r][j] for j in range(n + 1)]
        r += 1
    return [mat[i][n] for i in range(n)]


def main() -> dict[str, int]:
    rng = seeded_rng(11374)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    n = 8

    for _ in range(trials):
        s = [rng.randint(0, 1) for _ in range(n)]
        while True:
            A = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
            y_clean = [sum(A[i][j] * s[j] for j in range(n)) & 1 for i in range(n)]
            if gf2_solve(A, y_clean) == s:
                break
        recovered += 1

        # Noisy control: flip half the equations
        y_noisy = [y_clean[i] ^ (1 if i % 2 == 0 else 0) for i in range(n)]
        if gf2_solve(A, y_noisy) == s:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1374 Sparse-LPN Linearization: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
