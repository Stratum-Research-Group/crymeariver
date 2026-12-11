#!/usr/bin/env python3
"""
C623: Shamir (t, n) Secret Sharing Threshold Boundary Verification
==================================================================
Demonstrates the exact information-theoretic threshold of (t=3, n=5) Shamir
secret sharing over F_p:
- Attack (t shares): Any 3 shares recover the exact secret `s = f(0)` via
  Lagrange interpolation (`20/20`).
- Control (t-1 shares): Interpolating only 2 shares yields a wrong value
  (`0/20` recovered; every secret in F_p is equally consistent).
"""

KIND = "model"
import random

PRIME = (1 << 127) - 1


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % PRIME
    return acc


def lagrange_at_zero(points: list[tuple[int, int]]) -> int:
    total = 0
    for i, (xi, yi) in enumerate(points):
        num, den = 1, 1
        for j, (xj, _) in enumerate(points):
            if i != j:
                num = (num * (-xj)) % PRIME
                den = (den * (xi - xj)) % PRIME
        total = (total + yi * num * pow(den, -1, PRIME)) % PRIME
    return total


def main():
    rng = random.Random(2026)
    trials = 20
    t_recovered = 0
    tm1_ctrl = 0

    for _ in range(trials):
        secret = rng.randrange(1, PRIME)
        coeffs = [secret, rng.randrange(1, PRIME), rng.randrange(1, PRIME)]
        shares = [(x, eval_poly(coeffs, x)) for x in range(1, 6)]

        # 3 shares recover secret
        if lagrange_at_zero(shares[:3]) == secret:
            t_recovered += 1

        # Control: 2 shares (t - 1) cannot recover secret
        if lagrange_at_zero(shares[:2]) == secret:
            tm1_ctrl += 1

    print(f"c891_shamir_threshold_boundary: t3_recovered={t_recovered}/{trials}, tm1_ctrl={tm1_ctrl}/{trials}")
    assert t_recovered == trials
    assert tm1_ctrl == 0
    return {"t_recovered": t_recovered, "tm1_ctrl": tm1_ctrl}


if __name__ == "__main__":
    main()
