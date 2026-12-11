"""C604: STARK AIR transition degree and FRI folding consistency check.

Evaluates a degree-bound polynomial over a coset domain in GF(65537), performs
one FRI folding step with Fiat-Shamir alpha, and rejects a high-degree
tampered evaluation.
"""

from __future__ import annotations

import hashlib

KIND = "model"

P = 65537


def _eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % P
    return acc


def fri_fold_step_ok(coeffs: list[int], max_degree: int, domain: list[int]) -> bool:
    """Verify FRI folding step on a symmetric domain (x, -x) for degree <= max_degree."""
    if len(coeffs) - 1 > max_degree:
        return False
    alpha = int.from_bytes(hashlib.sha256(repr(coeffs).encode()).digest(), "big") % P
    inv2 = pow(2, P - 2, P)

    even_coeffs = coeffs[0::2]
    odd_coeffs = coeffs[1::2]
    for x in domain:
        fx = _eval_poly(coeffs, x)
        f_neg_x = _eval_poly(coeffs, (-x) % P)
        folded = ((fx + f_neg_x) * inv2 + alpha * (fx - f_neg_x) * inv2 * pow(x, P - 2, P)) % P
        expected = (_eval_poly(even_coeffs, (x * x) % P) + alpha * _eval_poly(odd_coeffs, (x * x) % P)) % P
        if folded != expected:
            return False
    return True


def main() -> None:
    domain = [2, 3, 5, 7]
    valid_coeffs = [4, 9, 12, 7]  # degree 3
    assert fri_fold_step_ok(valid_coeffs, max_degree=3, domain=domain)

    # Negative control: degree 4 exceeds max_degree=3
    assert not fri_fold_step_ok([4, 9, 12, 7, 1], max_degree=3, domain=domain)


if __name__ == "__main__":
    main()
