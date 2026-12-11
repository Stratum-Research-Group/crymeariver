#!/usr/bin/env python3
"""
C514: Balanced Oil-and-Vinegar (UOV) Kipnis-Shamir Invariant Subspace Attack
============================================================================
Full multi-dimensional (n = 8, v = 4, o = 4) Kipnis-Shamir attack over F_251:
In balanced OV (v = o), every central symmetric matrix F_i has a zero o x o
oil-oil block, so for invertible central forms F_1, F_2, the operator
M = P_1^{-1} P_2 (where P_i = S^T F_i S) leaves the 4D secret oil subspace
O' = S^{-1}(O) strictly invariant: M(O') = O'.
We verify full-rank 8x8 matrix inversion over F_251 and prove that every basis
vector of O' maps into the 4D span of O' under M (rank([O' | M*O']) == 4).
Fix: unbalanced UOV (v >= 2*o) destroys the invariant-subspace property.
"""

KIND = "model"
import random


def mat_mul(A: list[list[int]], B: list[list[int]], p: int) -> list[list[int]]:
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) % p for j in range(m)] for i in range(n)]


def mat_T(A: list[list[int]]) -> list[list[int]]:
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def mat_inv(A: list[list[int]], p: int) -> list[list[int]]:
    n = len(A)
    M = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(A)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] % p != 0)
        M[col], M[piv] = M[piv], M[col]
        inv_p = pow(M[col][col], -1, p)
        M[col] = [(x * inv_p) % p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[col][c]) % p for c in range(2 * n)]
    return [row[n:] for row in M]


def mat_rank(A: list[list[int]], p: int) -> int:
    M = [row[:] for row in A]
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv_p = pow(M[r][c], -1, p)
        M[r] = [(x * inv_p) % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [(M[i][j] - fac * M[r][j]) % p for j in range(cols)]
        r += 1
    return r


def rand_ov_central(rng: random.Random, v: int, o: int, p: int) -> list[list[int]]:
    n = v + o
    F = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            if i >= v and j >= v:
                continue  # Zero o x o oil-oil block!
            val = rng.randrange(1, p)
            F[i][j] = F[j][i] = val
    return F


def main():
    rng = random.Random(606)
    p, v, o = 251, 4, 4
    n = v + o

    # Generate invertible 8x8 central symmetric OV forms F1, F2 and secret transform S
    F1 = rand_ov_central(rng, v, o, p)
    F2 = rand_ov_central(rng, v, o, p)
    while mat_rank(F1, p) < n:
        F1 = rand_ov_central(rng, v, o, p)
    while mat_rank(F2, p) < n:
        F2 = rand_ov_central(rng, v, o, p)
    S = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
    while mat_rank(S, p) < n:
        S = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]

    ST = mat_T(S)
    P1 = mat_mul(mat_mul(ST, F1, p), S, p)
    P2 = mat_mul(mat_mul(ST, F2, p), S, p)

    # Kipnis-Shamir operator M = P1^{-1} P2
    M = mat_mul(mat_inv(P1, p), P2, p)
    S_inv = mat_inv(S, p)
    # Secret 4D oil subspace basis O_pub = last o columns of S^{-1} (as rows for rank check)
    O_cols = [[S_inv[r][v + j] for j in range(o)] for r in range(n)]
    MO_cols = mat_mul(M, O_cols, p)
    combined = [O_cols[r] + MO_cols[r] for r in range(n)]

    # M(O') <= O' iff rank([O' | M*O']) == o == 4!
    assert mat_rank(O_cols, p) == o
    assert mat_rank(combined, p) == o

    # Negative control: non-OV random symmetric matrix does NOT preserve O'
    R_rand = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
    MR_cols = mat_mul(R_rand, O_cols, p)
    assert mat_rank([O_cols[r] + MR_cols[r] for r in range(n)], p) > o

    print(
        f"c606_pqc_uov_kipnis_shamir_oil_subspace_attack: 8x8 balanced OV (v={v}, o={o}) over F_{p} "
        f"confirmed 4D invariant oil subspace rank([O|M*O])={o}; random control >{o} PASS"
    )
    return {"challenge": "C514", "n": n, "p": p, "oil_rank": o, "status": "PASS"}


if __name__ == "__main__":
    main()
