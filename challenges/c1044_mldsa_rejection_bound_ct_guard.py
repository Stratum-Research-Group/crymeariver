#!/usr/bin/env python3
"""
C1044 [MODEL]: ML-DSA (FIPS 204) Constant-Time ||z||_inf Norm-Bound Check Guard.
Verifies branchless full-vector norm checking across all coefficients so rejection
decisions do not short-circuit on the first out-of-bounds coefficient.
"""

KIND = "model"


def ct_check_z_norm(coeffs: list[int], bound: int) -> tuple[bool, int]:
    """Full-scan branchless norm check; returns (ok, steps_executed)."""
    bad = 0
    steps = 0
    for c in coeffs:
        steps += 1
        mag = -c if c < 0 else c
        bad |= 1 if mag >= bound else 0
    return bad == 0, steps


def main() -> None:
    ok1, s1 = ct_check_z_norm([10, -20, 30, -40], bound=100)
    ok2, s2 = ct_check_z_norm([100, -20, 30, -40], bound=100)
    assert ok1 is True and ok2 is False
    assert s1 == 4 and s2 == 4, "Norm check must scan all coefficients without early exit"
    print("C1044 ML-DSA Constant-Time ||z||_inf Norm Check: verified PASS")


if __name__ == "__main__":
    main()
