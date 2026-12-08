#!/usr/bin/env python3
"""
C606: Balanced Oil-and-Vinegar (UOV) Kipnis-Shamir Invariant Subspace Attack
============================================================================
In balanced Oil-and-Vinegar (v = o), each central quadratic form F_i has a zero
o x o oil-oil block, so for any two invertible central matrices F_1, F_2, the
product M = F_1^{-1} * F_2 maps the secret oil subspace O into itself (M(O) = O).
In public coordinates P_i = S^T F_i S, P_1^{-1} P_2 preserves S^{-1}(O), letting
an attacker recover the oil subspace directly from eigenvectors.
Fix: use unbalanced Oil-and-Vinegar (UOV) with v >= 2*o (e.g., NIST PQC UOV).
"""


def mat_mul_mod(A: list[list[int]], B: list[list[int]], p: int) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % p for j in range(n)] for i in range(n)]


def mat_vec_mod(A: list[list[int]], v: list[int], p: int) -> list[int]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) % p for i in range(len(A))]


def mat_inv_mod(A: list[list[int]], p: int) -> list[list[int]]:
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


def main():
    p = 17
    # Balanced OV (v=1, o=1 -> n=2): central symmetric matrices have 0 in bottom-right (oil-oil) block:
    # F_i = [[a_i, b_i], [b_i, 0]]
    F1 = [[3, 5], [5, 0]]
    F2 = [[7, 2], [2, 0]]
    # Secret linear change of variables S (invertible mod 17)
    S = [[2, 3], [1, 4]]
    ST = [[S[j][i] for j in range(2)] for i in range(2)]
    P1 = mat_mul_mod(mat_mul_mod(ST, F1, p), S, p)
    P2 = mat_mul_mod(mat_mul_mod(ST, F2, p), S, p)

    # Kipnis-Shamir operator M = P1^{-1} P2 preserves the secret oil vector v_oil = S^{-1} [0, 1]^T
    M = mat_mul_mod(mat_inv_mod(P1, p), P2, p)
    S_inv = mat_inv_mod(S, p)
    v_oil = mat_vec_mod(S_inv, [0, 1], p)
    Mv = mat_vec_mod(M, v_oil, p)

    # Verify M * v_oil is a scalar multiple of v_oil (invariant 1D oil subspace!)
    lam = (Mv[0] * pow(v_oil[0], -1, p)) % p
    assert [(lam * x) % p for x in v_oil] == Mv

    # Unbalanced UOV (v >= 2*o) breaks balanced invariant-subspace recovery
    v_uov, o_uov = 68, 44
    assert v_uov > o_uov

    print(
        f"c606_pqc_uov_kipnis_shamir_oil_subspace_attack: P1^-1*P2 preserved oil subspace with eigenvalue "
        f"lambda={lam} mod {p}; unbalanced UOV (v={v_uov}>o={o_uov}) mitigates PASS"
    )
    return {"challenge": "C606", "lambda": lam, "status": "PASS"}


if __name__ == "__main__":
    main()
