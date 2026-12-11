#!/usr/bin/env python3
"""
C633: Shamir Secret Sharing Tompa-Woll Cheater Attack & Feldman VSS Fix
=======================================================================
Vulnerable behavior:
  In plain Shamir Secret Sharing over GF(p), a malicious participant `i`
  holding share `(x_i, y_i)` can submit a modified share `y_i' = y_i + delta`
  during `t`-of-`n` reconstruction. Because Lagrange interpolation at 0 is
  linear (`S = sum L_j(0) * y_j`), choosing `delta = (S_target - S) * L_i(0)^{-1}`
  causes honest participants to reconstruct the attacker's chosen fake
  secret `S_target`, while the cheater can still recover the true `S`.

Fix:
  Use Feldman Verifiable Secret Sharing (VSS): the dealer publishes
  commitments `C_k = g^{a_k} mod P` and every participant verifies
  `g^{y_i} == prod C_k^{x_i^k} mod P` before Lagrange interpolation.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4  # Order-Q generator mod P


def eval_poly(coeffs: list[int], x: int, mod: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % mod
    return acc


def lagrange_coeff_at_zero(xs: list[int], idx: int, mod: int) -> int:
    xi = xs[idx]
    num, den = 1, 1
    for j, xj in enumerate(xs):
        if j != idx:
            num = (num * (-xj)) % mod
            den = (den * (xi - xj)) % mod
    return (num * pow(den, -1, mod)) % mod


def reconstruct(shares: list[tuple[int, int]], mod: int) -> int:
    xs = [x for x, _ in shares]
    return sum(y * lagrange_coeff_at_zero(xs, i, mod) for i, (_, y) in enumerate(shares)) % mod


def feldman_commit(coeffs: list[int]) -> list[int]:
    return [pow(G, c, P) for c in coeffs]


def feldman_verify(x: int, y: int, commits: list[int]) -> bool:
    lhs = pow(G, y % Q, P)
    rhs = 1
    x_pow = 1
    for c in commits:
        rhs = (rhs * pow(c, x_pow, P)) % P
        x_pow = (x_pow * x) % Q
    return lhs == rhs


def main():
    rng = seeded_rng(398)
    secret = rng.randrange(1, Q)
    t = 3
    coeffs = [secret] + [rng.randrange(1, Q) for _ in range(t - 1)]
    shares = [(x, eval_poly(coeffs, x, Q)) for x in range(1, 6)]
    commits = feldman_commit(coeffs)

    # Honest reconstruction
    subset = shares[:t]
    assert reconstruct(subset, Q) == secret

    # Attack: cheater at index 0 biases reconstructed secret to S_target
    target_secret = (secret + 133742) % Q
    xs = [x for x, _ in subset]
    L0 = lagrange_coeff_at_zero(xs, 0, Q)
    delta = ((target_secret - secret) * pow(L0, -1, Q)) % Q
    cheated_share = (subset[0][0], (subset[0][1] + delta) % Q)
    cheated_subset = [cheated_share] + subset[1:]

    reconstructed = reconstruct(cheated_subset, Q)
    assert reconstructed == target_secret
    # Cheater recovers true secret from the biased output
    cheater_recovered = (reconstructed - delta * L0) % Q
    assert cheater_recovered == secret

    # Fix: Feldman VSS detects the tampered share immediately
    assert all(feldman_verify(x, y, commits) for x, y in subset)
    assert not feldman_verify(cheated_share[0], cheated_share[1], commits)

    print("c633_shamir_unverified_share_cheating: Tompa-Woll share delta biased secret to target, Feldman VSS caught tampered share PASS")
    return {"biased": True, "vss_caught": True}


if __name__ == "__main__":
    main()
