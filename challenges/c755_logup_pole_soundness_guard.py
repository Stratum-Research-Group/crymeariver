#!/usr/bin/env python3
"""
C755 [MODEL]: LogUp Rational-Sum Lookup Argument Zero-Denominator Pole Guard.
Verifies that the Fiat-Shamir lookup challenge alpha is not in the lookup table
(alpha != t_i mod p) before computing 1 / (alpha - t_i), preventing division-by-zero
soundness breaks.
"""

KIND = "model"
P = 2147483647  # Mersenne prime 2^31 - 1


def logup_eval_sum(table: list[int], alpha: int) -> int:
    if any((alpha - t) % P == 0 for t in table):
        raise ZeroDivisionError("LogUp challenge alpha hits table pole")
    return sum(pow((alpha - t) % P, -1, P) for t in table) % P


def main() -> None:
    tbl = [10, 20, 30, 40]
    val = logup_eval_sum(tbl, alpha=99)
    assert 0 <= val < P

    pole_rejected = False
    try:
        logup_eval_sum(tbl, alpha=20)
    except ZeroDivisionError:
        pole_rejected = True
    assert pole_rejected, "LogUp must reject challenge hitting table pole"
    print("C755 LogUp Pole Soundness Guard: verified PASS")


if __name__ == "__main__":
    main()
