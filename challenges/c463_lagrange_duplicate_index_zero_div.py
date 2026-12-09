#!/usr/bin/env python3
"""
C463: Threshold Lagrange Duplicate-Index Collapse / DoS
=======================================================
Vulnerable behavior:
  In t-of-n threshold cryptography (Shamir / FROST / Threshold ECDSA),
  Lagrange interpolation computes `den = prod_{j != i} (x_i - x_j) mod Q`
  and inverts `den` modulo `Q`. If a combiner does not validate that all
  submitted participant indices `x_i` are distinct and non-zero, a single
  malicious party submitting a duplicate index `x_2 == x_1` causes
  `den == 0` (`ZeroDivisionError` / `ValueError: base is not invertible`),
  crashing the threshold signing/decryption ceremony.

Fix:
  Strictly validate `all(1 <= x < Q)` and `len(set(xs)) == len(xs)` before
  computing Lagrange coefficients.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

Q = 1000000289


def lagrange_vulnerable(xs: list[int], idx: int) -> int:
    xi = xs[idx]
    num, den = 1, 1
    for j, xj in enumerate(xs):
        if j != idx:
            num = (num * (-xj)) % Q
            den = (den * (xi - xj)) % Q
    return (num * pow(den, -1, Q)) % Q


def lagrange_fixed(xs: list[int], idx: int) -> int:
    if len(set(xs)) != len(xs) or any(not (1 <= x < Q) for x in xs):
        raise ValueError("Duplicate or invalid participant index rejected")
    return lagrange_vulnerable(xs, idx)


def main():
    # Vulnerable: duplicate index [1, 1, 3] crashes pow(0, -1, Q)
    crashed = False
    try:
        lagrange_vulnerable([1, 1, 3], 0)
    except ValueError:
        crashed = True
    assert crashed

    # Fixed: cleanly rejects duplicate index before inversion
    rejected = False
    try:
        lagrange_fixed([1, 1, 3], 0)
    except ValueError as exc:
        rejected = "Duplicate" in str(exc)
    assert rejected

    # Distinct valid indices succeed and sum to 1 mod Q
    xs = [1, 2, 3]
    assert sum(lagrange_fixed(xs, i) for i in range(len(xs))) % Q == 1

    print("c463_lagrange_duplicate_index_zero_div: duplicate index crashed unguarded Lagrange combiner, distinct-index validation fix rejects cleanly PASS")
    return {"vuln_crashed": True, "fixed_validated": True}


if __name__ == "__main__":
    main()
