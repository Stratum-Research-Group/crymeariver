#!/usr/bin/env python3
"""
C110: Proactive Secret Sharing (Shamir 3-of-5 Share Refresh)
============================================================
Demonstrates zero-constant polynomial share refreshing for Shamir 3-of-5:
- Adding `g(x) = r1*x + r2*x^2` (with `g(0) = 0`) to every share produces a new
  epoch of shares that still reconstruct the exact same secret (`20/20`).
- Mixing old-epoch and new-epoch shares fails to reconstruct the secret (`0/20`),
  invalidating stolen shares from prior epochs without changing the secret.
"""

KIND = "attack"
import secrets

PRIME = (1 << 127) - 1  # Mersenne prime M127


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
    trials = 20
    refreshed_ok = 0
    mixed_epoch_ok = 0

    for _ in range(trials):
        secret = secrets.randbelow(PRIME)
        f = [secret, secrets.randbelow(PRIME), secrets.randbelow(PRIME)]
        old_shares = [(x, eval_poly(f, x)) for x in range(1, 6)]

        # Zero-constant refresh polynomial g(0) = 0
        g = [0, secrets.randbelow(PRIME), secrets.randbelow(PRIME)]
        new_shares = [(x, (y + eval_poly(g, x)) % PRIME) for x, y in old_shares]

        if lagrange_at_zero(new_shares[:3]) == secret:
            refreshed_ok += 1

        # Mix 2 old shares + 1 new share -> should not reconstruct secret
        mixed = [old_shares[0], old_shares[1], new_shares[2]]
        if lagrange_at_zero(mixed) == secret:
            mixed_epoch_ok += 1

    print(
        f"c110_shamir_share_refresh: refreshed_ok={refreshed_ok}/{trials}, "
        f"mixed_epoch_leak={mixed_epoch_ok}/{trials}"
    )
    assert refreshed_ok == trials
    assert mixed_epoch_ok == 0


if __name__ == "__main__":
    main()
