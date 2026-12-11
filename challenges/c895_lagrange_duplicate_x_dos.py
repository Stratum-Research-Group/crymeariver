#!/usr/bin/env python3
"""
C627: Threshold Lagrange Interpolation Duplicate-x Zero-Division DoS
====================================================================
Demonstrates why threshold secret-sharing & FROST/ECDSA aggregators MUST
validate participant indices before computing Lagrange coefficients:
- Submitting a duplicate participant index (`x_j == x_i`) makes the denominator
  `(x_i - x_j) == 0`, triggering `ValueError` / zero-division DoS in naive
  Lagrange interpolation (`20/20` crashes).
- Control: Pre-interpolation validation (`len(set(xs)) == len(xs)` and
  `all(x != 0 for x in xs)`) cleanly rejects invalid share sets without
  crashing (`0/20` crashes).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c892_shamir_tompa_woll_cheating import Q, reconstruct


def safe_reconstruct(xs: list[int], ys: list[int]) -> int | None:
    if len(xs) != len(ys) or len(set(xs)) != len(xs) or any(x % Q == 0 for x in xs):
        return None
    return reconstruct(xs, ys)


def main():
    rng = seeded_rng(328)
    trials = 20
    crashed_naive = 0
    crashed_safe = 0

    for _ in range(trials):
        dup_x = rng.randrange(1, 100)
        xs_evil = [dup_x, dup_x, dup_x + 1]
        ys_evil = [rng.randrange(1, Q - 1) for _ in range(3)]

        try:
            reconstruct(xs_evil, ys_evil)
        except ValueError:
            crashed_naive += 1

        try:
            res = safe_reconstruct(xs_evil, ys_evil)
            if res is not None:
                crashed_safe += 1
        except Exception:
            crashed_safe += 1

    assert crashed_naive == trials
    assert crashed_safe == 0
    print(f"c895_lagrange_duplicate_x_dos: naive_crashed={crashed_naive}/{trials}, validated_ctrl={crashed_safe}/{trials}")


if __name__ == "__main__":
    main()
