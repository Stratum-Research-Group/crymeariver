#!/usr/bin/env python3
"""
C476 [MODEL]: HAWK Lattice-Isomorphism Signature Symplectic Gram-Matrix & Norm Verifier.
Verifies HAWK public Gram-matrix symmetry/positivity and L2 signature norm bounds.
"""

KIND = "model"


def verify_hawk_gram_and_norm(q00: int, q01: int, q10: int, q11: int, s0: int, s1: int, bound_sq: int) -> bool:
    """Check Q is symmetric, det(Q) == 1 (unimodular lattice isomorphism), and ||s||_Q^2 <= bound_sq."""
    if q01 != q10:
        return False
    if (q00 * q11 - q01 * q10) != 1:
        return False
    if q00 <= 0 or q11 <= 0:
        return False
    q_norm = q00 * s0 * s0 + 2 * q01 * s0 * s1 + q11 * s1 * s1
    return 0 < q_norm <= bound_sq


def main() -> None:
    # Unimodular symmetric positive-definite Gram matrix B^T * B for B = [[2, 1], [1, 1]] -> [[5, 3], [3, 2]]
    assert verify_hawk_gram_and_norm(5, 3, 3, 2, s0=1, s1=-1, bound_sq=10)
    # Non-unimodular det != 1 or oversized signature vector rejected
    assert not verify_hawk_gram_and_norm(5, 3, 3, 3, s0=1, s1=-1, bound_sq=10)
    assert not verify_hawk_gram_and_norm(5, 3, 3, 2, s0=4, s1=4, bound_sq=10)
    print("C476 HAWK Lattice-Isomorphism Gram & Norm Guard: verified PASS")


if __name__ == "__main__":
    main()
