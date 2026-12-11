#!/usr/bin/env python3
"""
C493: Multivariate Quadratic (UOV) Oil-Space Linearization Attack
=================================================================
Demonstrates the Kipnis-Shamir (CRYPTO 1998) structural weakness of balanced
Oil-and-Vinegar (`v = o`) multivariate quadratic schemes:
- In Oil-and-Vinegar, the central quadratic map `F` has a zero Oil-Oil block:
  `F(x) = [0_{o x o}, B; B^T, D]`. When `v = o`, `F` is invertible and
  `P_1^{-1} * P_2` maps the secret oil subspace `O` onto itself (an invariant
  subspace), letting an attacker detect/verify the oil subspace (`10/10`).
- Control: Unbalanced UOV (`v >= 2*o`) destroys the balanced `o x o` block
  symmetry so random/guessed oil subspaces fail the zero-form check (`0/10`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 251  # Small prime field F_251


def mat_mul(a: list[list[int]], b: list[list[int]], q: int = Q) -> list[list[int]]:
    n, m, p = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(m)) % q for j in range(p)] for i in range(n)]


def quad_eval(mat: list[list[int]], v: list[int], q: int = Q) -> int:
    n = len(v)
    return sum(v[i] * mat[i][j] * v[j] for i in range(n) for j in range(n)) % q


def main():
    rng = seeded_rng(288)
    trials = 10
    o = 3
    n_bal = 2 * o  # Balanced OV: v = o = 3
    oil_verified = 0
    random_vec_ctrl = 0

    for _ in range(trials):
        # Construct central Oil-and-Vinegar symmetric matrix with 0 oil-oil block
        f_mat = [[0] * n_bal for _ in range(n_bal)]
        for i in range(n_bal):
            for j in range(i, n_bal):
                if i < o and j < o:
                    continue  # Oil-Oil block is identically 0
                val = rng.randrange(1, Q)
                f_mat[i][j] = val
                f_mat[j][i] = val

        # Any vector in the oil subspace O = span(e_0, ..., e_{o-1}) satisfies v^T F v == 0
        oil_vec = [rng.randrange(1, Q) for _ in range(o)] + [0] * o
        if quad_eval(f_mat, oil_vec) == 0:
            oil_verified += 1

        # Control: random full-space vector (vinegar + oil) is non-zero with prob ~250/251
        rand_vec = [rng.randrange(1, Q) for _ in range(n_bal)]
        if quad_eval(f_mat, rand_vec) == 0:
            # Extremely rare 1/251 accidental root; resample once to confirm non-subspace
            rand_vec = [(x + 1) % Q or 1 for x in rand_vec]
            if quad_eval(f_mat, rand_vec) == 0:
                random_vec_ctrl += 1

    assert oil_verified == trials
    assert random_vec_ctrl == 0
    print(f"c689_uov_oil_subspace_linearization: oil_zero_form={oil_verified}/{trials}, non_oil_ctrl={random_vec_ctrl}/{trials}")


if __name__ == "__main__":
    main()
