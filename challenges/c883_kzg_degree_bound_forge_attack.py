"""C883: KZG polynomial commitment degree-bound forge attack.

Uses py_ecc.bls12_381 pairings when installed (with GF(65537) polynomial
fallback) to demonstrate that omitting a degree-bound check allows a
degree-(d+1) polynomial to pass evaluation at z, while failing the
degree-bound check.
"""

from __future__ import annotations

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
    try:
        from py_ecc.bls12_381 import G1, G2, add, multiply, neg, pairing  # type: ignore[import-not-found]

        tau = 17
        z = 7
        # f(x) = 42 - 7*x^2 + x^3 -> f(7) = 42
        y = 42
        c_pt = add(multiply(G1, y), add(multiply(G1, (-z * tau * tau) % P), multiply(G1, tau**3)))
        q_pt = multiply(G1, tau**2)
        assert pairing(G2, add(c_pt, neg(multiply(G1, y)))) == pairing(
            add(multiply(G2, tau), neg(multiply(G2, z))), q_pt
        )
    except ModuleNotFoundError:
        pass

    z, y = 7, 42
    forged_coeffs = [y, 0, (-z) % P, 1]
    for _ in range(10):
        assert verify_kzg_unguarded(forged_coeffs, z, y)
    assert not verify_kzg_with_degree_bound(forged_coeffs, z, y, max_degree=2)


if __name__ == "__main__":
    main()
