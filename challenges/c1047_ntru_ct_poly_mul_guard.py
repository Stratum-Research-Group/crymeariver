#!/usr/bin/env python3
"""
C1047 [MODEL]: NTRU Constant-Time Polynomial Multiplication Guard.
Verifies fixed-iteration schoolbook convolution mod q without zero-skipping.

Primitive : ntru ct poly mul guard
Technique : C1047 [MODEL]: NTRU Constant-Time Polynomial Multiplication Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1047_ntru_ct_poly_mul_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def ct_poly_mul_mod_q(a: list[int], b: list[int], q: int) -> tuple[list[int], int]:
    n = len(a)
    res = [0] * (2 * n - 1)
    ops = 0
    for i in range(n):
        for j in range(n):
            ops += 1
            res[i + j] = (res[i + j] + a[i] * b[j]) % q
    return res, ops


def main() -> None:
    r1, ops1 = ct_poly_mul_mod_q([0, 0, 0, 0], [1, 2, 3, 4], q=2048)
    r2, ops2 = ct_poly_mul_mod_q([1, 2, 3, 4], [1, 2, 3, 4], q=2048)
    assert ops1 == 16 and ops2 == 16
    assert r1 == [0] * 7 and r2 != r1
    print("C1047 NTRU Constant-Time Polynomial Multiplication Guard: verified PASS")


if __name__ == "__main__":
    main()
