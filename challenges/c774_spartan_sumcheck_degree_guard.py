#!/usr/bin/env python3
"""
C774 [MODEL]: Spartan Sum-Check Round-Polynomial Degree & Claim-Consistency Guard.
Verifies that each sum-check round univariate polynomial g_j(X) has degree <= d
and satisfies g_j(0) + g_j(1) == claimed_sum mod p.
"""

KIND = "model"
P = 2147483647


def verify_sumcheck_round(coeffs: list[int], claimed_sum: int, max_deg: int) -> bool:
    if len(coeffs) - 1 > max_deg:
        return False
    g0 = coeffs[0] % P
    g1 = sum(coeffs) % P
    return (g0 + g1) % P == claimed_sum % P


def main() -> None:
    # g(X) = 3 + 2X + 5X^2 -> g(0)=3, g(1)=10, g(0)+g(1)=13
    assert verify_sumcheck_round([3, 2, 5], claimed_sum=13, max_deg=2)
    assert not verify_sumcheck_round([3, 2, 5, 1], claimed_sum=14, max_deg=2)
    assert not verify_sumcheck_round([3, 2, 5], claimed_sum=14, max_deg=2)
    print("C774 Spartan Sum-Check Round Degree & Consistency Guard: verified PASS")


if __name__ == "__main__":
    main()
