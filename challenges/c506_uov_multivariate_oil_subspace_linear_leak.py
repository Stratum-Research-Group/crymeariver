#!/usr/bin/env python3
"""
C506: Balanced Oil & Vinegar (OV) Kipnis-Shamir Oil-Subspace Leak
=================================================================
Vulnerable behavior:
  In Oil-and-Vinegar multivariate quadratic (MQ) signatures over GF(q),
  central quadratic forms `F_k` have zero oil-oil cross terms: in block
  form `[[A_k, B_k], [B_k^T, 0]]` where the bottom-right `o x o` block is 0.
  Kipnis & Shamir (CRYPTO 1998) showed that for *balanced* parameters
  (`v = o`), `F_1^{-1} * F_2` maps the secret oil subspace `O` into itself
  (an invariant subspace of dimension `o`), allowing recovery of `O` from
  the public key alone.

Fix:
  Use *Unbalanced* Oil and Vinegar (UOV) with `v >= 2 * o` (e.g., MAYO /
  UOV-III) so the `o x o` zero block is strictly smaller than `v` and
  `F_1^{-1} * F_2` no longer preserves the oil subspace.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 251  # Prime field GF(251)


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % Q for j in range(n)] for i in range(n)]


def mat_inv(A: list[list[int]]) -> list[list[int]] | None:
    n = len(A)
    M = [A[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] % Q != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, Q)
        M[col] = [(v * inv) % Q for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[col][c]) % Q for c in range(2 * n)]
    return [row[n:] for row in M]


def random_ov_matrix(v: int, o: int, rng) -> list[list[int]]:
    n = v + o
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            if i >= v and j >= v:
                continue  # Oil-oil block is strictly zero
            val = rng.randrange(1, Q)
            M[i][j] = val
            M[j][i] = val
    return M


def check_oil_invariant(F1: list[list[int]], F2: list[list[int]], v: int, o: int) -> bool:
    inv1 = mat_inv(F1)
    if inv1 is None:
        return False
    W = mat_mul(inv1, F2)
    # Oil subspace O = span{e_v, ..., e_{v+o-1}} is invariant under W iff
    # top-right v x o block of W is identically zero!
    return all(W[i][j] == 0 for i in range(v) for j in range(v, v + o))


def main():
    rng = seeded_rng(429)

    # Vulnerable: balanced OV (v = o = 3) -> F1^{-1} * F2 ALWAYS preserves O!
    while True:
        F1_bal = random_ov_matrix(3, 3, rng)
        F2_bal = random_ov_matrix(3, 3, rng)
        if mat_inv(F1_bal) is not None:
            break
    assert check_oil_invariant(F1_bal, F2_bal, 3, 3), "Balanced OV (v=o) must have invariant oil subspace under F1^-1 F2"

    # Fixed: unbalanced UOV (v = 6, o = 3, v = 2*o) -> oil subspace NOT invariant!
    while True:
        F1_uov = random_ov_matrix(6, 3, rng)
        F2_uov = random_ov_matrix(6, 3, rng)
        if mat_inv(F1_uov) is not None:
            break
    assert not check_oil_invariant(F1_uov, F2_uov, 6, 3), "Unbalanced UOV (v=2o) must break Kipnis-Shamir invariance"

    print("c506_uov_multivariate_oil_subspace_linear_leak: balanced OV (v=o) exposed invariant oil subspace, unbalanced UOV (v=2o) fix breaks invariance PASS")
    return {"balanced_invariant": True, "unbalanced_invariant": False}


if __name__ == "__main__":
    main()
