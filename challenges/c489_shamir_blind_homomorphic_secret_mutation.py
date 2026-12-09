#!/usr/bin/env python3
"""
C489: Shamir Secret Sharing Blind Homomorphic Secret Mutation
=============================================================
Vulnerable behavior:
  Because Shamir Secret Sharing is linear over GF(Q), every shareholder
  can locally multiply their share by `2` (or add a public constant `delta`)
  WITHOUT EVER RECONSTRUCTING OR LEARNING `S` — and when the shares are
  later combined, the reconstructed secret has silently mutated into
  `2*S + delta`! Without Feldman VSS commitments, no participant detects
  that the shared secret was blindly altered.

Fix:
  Publish Feldman VSS commitments `C_k = g^{a_k} mod P` for the original
  polynomial and verify `g^{y_i} == prod C_k^{x_i^k}` before reconstruction.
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
G = 4


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def reconstruct(shares: list[tuple[int, int]]) -> int:
    xs = [x for x, _ in shares]
    total = 0
    for i, (xi, yi) in enumerate(shares):
        num, den = 1, 1
        for j, xj in enumerate(xs):
            if j != i:
                num = (num * (-xj)) % Q
                den = (den * (xi - xj)) % Q
        total = (total + yi * num * pow(den, -1, Q)) % Q
    return total


def feldman_verify(x: int, y: int, commits: list[int]) -> bool:
    lhs = pow(G, y % Q, P)
    rhs, xp = 1, 1
    for c in commits:
        rhs = (rhs * pow(c, xp, P)) % P
        xp = (xp * x) % Q
    return lhs == rhs


def main():
    rng = seeded_rng(489)
    secret = rng.randrange(1, Q)
    coeffs = [secret, rng.randrange(1, Q), rng.randrange(1, Q)]
    shares = [(x, eval_poly(coeffs, x)) for x in range(1, 5)]
    commits = [pow(G, c, P) for c in coeffs]

    # Blind homomorphic mutation: every shareholder replaces y_i -> (2*y_i + 777) mod Q
    mutated = [(x, (2 * y + 777) % Q) for x, y in shares[:3]]
    assert reconstruct(mutated) == (2 * secret + 777) % Q

    # Fix: Feldman VSS rejects every blindly mutated share
    assert all(feldman_verify(x, y, commits) for x, y in shares[:3])
    assert all(not feldman_verify(x, y, commits) for x, y in mutated)

    print("c489_shamir_blind_homomorphic_secret_mutation: blind local share transform mutated S -> 2S+777 without learning S, Feldman VSS rejects PASS")
    return {"blind_mutated": True, "vss_rejected": True}


if __name__ == "__main__":
    main()
