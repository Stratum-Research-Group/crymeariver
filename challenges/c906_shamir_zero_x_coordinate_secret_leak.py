#!/usr/bin/env python3
"""
C638: Shamir / Feldman VSS Zero-Coordinate (`x = 0`) Secret Leak
================================================================
Vulnerable behavior:
  In Shamir Secret Sharing, the secret `S` is embedded as the constant
  term `f(0) = S` of a degree `t - 1` polynomial. If a dealer's share
  indexing loop starts at `x = 0` (`range(n)`) instead of `x = 1`
  (`range(1, n + 1)`), participant 0 directly receives `(0, f(0)) = (0, S)`
  in plaintext without needing any other shares!

Fix:
  Strictly enforce `1 <= x_i < Q` and distinct evaluation coordinates
  for all shares before distribution.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def deal_vulnerable(secret: int, t: int, n: int, rng) -> list[tuple[int, int]]:
    coeffs = [secret] + [rng.randrange(1, Q) for _ in range(t - 1)]
    # Bug: 0-indexed coordinates hand f(0) = secret to participant 0!
    return [(x, eval_poly(coeffs, x)) for x in range(n)]


def deal_fixed(secret: int, t: int, n: int, rng) -> list[tuple[int, int]]:
    coeffs = [secret] + [rng.randrange(1, Q) for _ in range(t - 1)]
    coords = list(range(1, n + 1))
    assert all(1 <= x < Q for x in coords) and len(set(coords)) == n
    return [(x, eval_poly(coeffs, x)) for x in coords]


def main():
    rng = seeded_rng(447)
    secret = rng.randrange(1, Q)

    # Vulnerable: participant 0 immediately gets the raw secret
    vuln_shares = deal_vulnerable(secret, t=3, n=5, rng=rng)
    assert vuln_shares[0] == (0, secret)

    # Fixed: all coordinates >= 1, no single share equals secret
    fixed_shares = deal_fixed(secret, t=3, n=5, rng=rng)
    assert all(x >= 1 and y != secret for x, y in fixed_shares)

    print("c906_shamir_zero_x_coordinate_secret_leak: 0-indexed share leaked f(0)=S directly, 1-indexed validation fix prevents PASS")
    return {"vuln_leaked": True, "fixed_safe": True}


if __name__ == "__main__":
    main()
