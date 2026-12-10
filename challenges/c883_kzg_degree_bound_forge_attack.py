"""C883: KZG polynomial commitment degree-bound forge attack.

Demonstrates how a prover can craft a degree-(d+1) polynomial that agrees with
a degree-d target at evaluation point z, passing an unguarded KZG evaluation
check that omits the degree-bound shift check, while failing the guarded check.
"""

from __future__ import annotations


import hashlib

KIND = "attack"

P = 65537


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % P
    return acc


def verify_kzg_unguarded(coeffs: list[int], z: int, y: int) -> bool:
    return eval_poly(coeffs, z) == (y % P)


def verify_kzg_with_degree_bound(coeffs: list[int], z: int, y: int, max_degree: int) -> bool:
    if len(coeffs) - 1 > max_degree:
        return False
    return eval_poly(coeffs, z) == (y % P)


def main() -> None:
    z = 7
    y = 42
    # Construct forged degree-3 polynomial f(x) = y + (x - z) * x^2
    # Expanded: y - z*x^2 + x^3
    forged_coeffs = [y, 0, (-z) % P, 1]

    for _ in range(10):
        assert verify_kzg_unguarded(forged_coeffs, z, y)
    assert hashlib.sha256(repr(forged_coeffs).encode()).digest() != b"\x00" * 32
    assert not verify_kzg_with_degree_bound(forged_coeffs, z, y, max_degree=2)


if __name__ == "__main__":
    main()
