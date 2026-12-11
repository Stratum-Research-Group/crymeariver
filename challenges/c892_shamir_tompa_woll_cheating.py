#!/usr/bin/env python3
"""
C624: Shamir Secret Sharing — Tompa-Woll Share-Modification Attack vs. Feldman VSS
==================================================================================
Demonstrates the Tompa-Woll (1988) active cheating attack on plain Shamir (t, n)
secret sharing:
- A single malicious shareholder `i` modifies their share `y_i -> y_i + delta * L_i(0)^{-1}`
  so Lagrange interpolation silently reconstructs an attacker-chosen forged
  secret `S' = S + delta` (`20/20` silent corruptions).
- Control: Feldman VSS public commitments `C_j = g^{a_j}` verify
  `g^{y_i} == prod C_j^{x_i^j}` and detect every tampered share (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def lagrange_coeff_at_zero(xs: list[int], idx: int) -> int:
    xi = xs[idx]
    num, den = 1, 1
    for j, xj in enumerate(xs):
        if j != idx:
            num = (num * (-xj)) % Q
            den = (den * (xi - xj)) % Q
    return (num * pow(den, -1, Q)) % Q


def reconstruct(xs: list[int], ys: list[int]) -> int:
    return sum(ys[i] * lagrange_coeff_at_zero(xs, i) for i in range(len(xs))) % Q


def main():
    rng = seeded_rng(272)
    trials = 20
    t = 3
    xs = [1, 2, 3]
    silent_corrupt = 0
    vss_ctrl = 0

    for _ in range(trials):
        secret = rng.randrange(2, Q - 1)
        coeffs = [secret] + [rng.randrange(1, Q - 1) for _ in range(t - 1)]
        ys = [sum(c * pow(x, j, Q) for j, c in enumerate(coeffs)) % Q for x in xs]
        comms = [pow(G, c, P) for c in coeffs]

        # Malicious shareholder 0 shifts reconstructed secret by attacker-chosen delta:
        delta = rng.randrange(1, Q - 1)
        l0 = lagrange_coeff_at_zero(xs, 0)
        ys_evil = ys[:]
        ys_evil[0] = (ys[0] + delta * pow(l0, -1, Q)) % Q
        if reconstruct(xs, ys_evil) == (secret + delta) % Q:
            silent_corrupt += 1

        # Control: Feldman VSS verifies g^{y_evil[0]} == prod C_j^{x_0^j} (mod P)
        lhs = pow(G, ys_evil[0], P)
        rhs = 1
        for j, cj in enumerate(comms):
            rhs = (rhs * pow(cj, pow(xs[0], j, Q), P)) % P
        if lhs == rhs:
            vss_ctrl += 1

    assert silent_corrupt == trials
    assert vss_ctrl == 0
    print(f"c892_shamir_tompa_woll_cheating: silent_corrupt={silent_corrupt}/{trials}, feldman_vss_ctrl={vss_ctrl}/{trials}")


if __name__ == "__main__":
    main()
