"""C864: Nova IVC relaxed R1CS folding step verification.

Folds two R1CS instances (u1, E1, W1) and (u2, E2, W2) with Fiat-Shamir
challenge r and cross-term T over GF(65537), verifying the folded relaxed R1CS
invariant A*Z o B*Z == u'*C*Z + E' and rejecting a tampered step.
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 65537


def _mat_vec(mat: list[list[int]], vec: list[int]) -> list[int]:
    return [sum(r[j] * vec[j] for j in range(len(vec))) % P for r in mat]


def _hadamard(x: list[int], y: list[int]) -> list[int]:
    return [(a * b) % P for a, b in zip(x, y, strict=True)]


def nova_fold_and_verify(
    A: list[list[int]],
    B: list[list[int]],
    C: list[list[int]],
    z1: list[int],
    u1: int,
    e1: list[int],
    z2: list[int],
    u2: int,
    e2: list[int],
    step: int,
) -> bool:
    """Fold two relaxed R1CS instances and verify the folded equation."""
    if step < 1:
        return False
    az1, bz1, cz1 = _mat_vec(A, z1), _mat_vec(B, z1), _mat_vec(C, z1)
    az2, bz2, cz2 = _mat_vec(A, z2), _mat_vec(B, z2), _mat_vec(C, z2)

    # Cross-term T = Az1 o Bz2 + Az2 o Bz1 - u1*Cz2 - u2*Cz1
    t = [
        (az1[i] * bz2[i] + az2[i] * bz1[i] - u1 * cz2[i] - u2 * cz1[i]) % P
        for i in range(len(A))
    ]
    r = int.from_bytes(hashlib.sha256(f"{step}:{t}".encode()).digest(), "big") % P
    if r == 0:
        return False

    z_fold = [(z1[i] + r * z2[i]) % P for i in range(len(z1))]
    u_fold = (u1 + r * u2) % P
    e_fold = [(e1[i] + r * t[i] + (r * r % P) * e2[i]) % P for i in range(len(A))]

    lhs = _hadamard(_mat_vec(A, z_fold), _mat_vec(B, z_fold))
    cz_fold = _mat_vec(C, z_fold)
    rhs = [(u_fold * cz_fold[i] + e_fold[i]) % P for i in range(len(A))]
    return lhs == rhs


def main() -> None:
    # Single-gate R1CS: x * y = z -> A=[0,1,0,0], B=[0,0,1,0], C=[0,0,0,1]
    A = [[0, 1, 0, 0]]
    B = [[0, 0, 1, 0]]
    C = [[0, 0, 0, 1]]
    z1 = [1, 3, 4, 12]
    z2 = [1, 5, 6, 30]
    assert nova_fold_and_verify(A, B, C, z1, 1, [0], z2, 1, [0], step=1)

    # Negative control: invalid step counter 0 and invalid witness z2
    assert not nova_fold_and_verify(A, B, C, z1, 1, [0], z2, 1, [0], step=0)
    assert not nova_fold_and_verify(A, B, C, z1, 1, [0], [1, 5, 6, 31], 1, [0], step=2)


if __name__ == "__main__":
    main()
