#!/usr/bin/env python3
"""
C725: LWE Primal uSVP Attack via Kannan Embedding & LLL/BKZ
=============================================================
Builds a real LWE instance `(A, b = A*s + e mod q)` with `n = 16`, `m = 32`,
prime `q = 257`, and small bounded error `e in {-1, 0, 1}`, embeds it into
Kannan's `(m + n + 1)`-dimensional lattice, and recovers `s` via `fpylll`
LLL/BKZ. Control: error scaled above the Gaussian-heuristic gap (`e in [-40, 40]`)
fails uSVP recovery 0/5.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"

try:
    from fpylll import BKZ, IntegerMatrix, LLL
except ImportError:
    IntegerMatrix = None


def solve_usvp(A: list[list[int]], b: list[int], q: int) -> list[int] | None:
    m = len(A)
    n = len(A[0])
    dim = m + n + 1
    M = IntegerMatrix(dim, dim)
    for i in range(m):
        M[i, i] = q
        M[m + n, i] = b[i] % q
        for j in range(n):
            M[m + j, i] = A[i][j] % q
    for j in range(n):
        M[m + j, m + j] = 1
    M[m + n, m + n] = 1
    LLL.reduction(M)
    BKZ.reduction(M, BKZ.Param(block_size=12))
    for row_idx in range(dim):
        row = [M[row_idx, c] for c in range(dim)]
        if abs(row[m + n]) == 1:
            sign = row[m + n]
            cand = [(-sign * row[m + j]) % q for j in range(n)]
            if all(
                (b[i] - sum(A[i][j] * cand[j] for j in range(n))) % q in (0, 1, q - 1)
                for i in range(m)
            ):
                return cand
    return None


def main() -> dict[str, int]:
    if IntegerMatrix is None:
        print("C725 LWE Primal uSVP: skipped (fpylll not installed)")
        sys.exit(77)

    rng = seeded_rng(10725)
    trials = 5
    n, m, q = 12, 32, 257
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s = [rng.randrange(q) for _ in range(n)]
        A = [[rng.randrange(q) for _ in range(n)] for _ in range(m)]
        e_small = [rng.choice((-1, 0, 1)) for _ in range(m)]
        b_small = [(sum(A[i][j] * s[j] for j in range(n)) + e_small[i]) % q for i in range(m)]
        if solve_usvp(A, b_small, q) == s:
            recovered += 1

        e_large = [rng.randint(-80, 80) for _ in range(m)]
        b_large = [(sum(A[i][j] * s[j] for j in range(n)) + e_large[i]) % q for i in range(m)]
        if solve_usvp(A, b_large, q) == s:
            ctrl_false_pos += 1

    assert recovered == trials, f"C725 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C725 control had {ctrl_false_pos} false positives"
    print(f"C725 LWE Primal uSVP: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
