#!/usr/bin/env python3
"""
C360: Proactive Secret Sharing (PSS) Missing Zero-Constant Refresh Check
========================================================================
Demonstrates why Proactive Secret Sharing (refreshing Shamir shares without
changing the secret `S`) MUST verify `C_0 == 1` (zero constant term) in the
refresh polynomial's Feldman VSS commitments:
- If a malicious participant deals a refresh polynomial `delta(x)` with
  `delta(0) != 0` and peers skip checking `C_0 == g^0 == 1`, adding the
  refresh shares silently corrupts the reconstructed secret `S -> S + delta(0)`
  (`20/20` silent corruptions).
- Control: Checking `C_0 == 1` (identity element) rejects `100%` of non-zero
  constant refresh polynomials (`0/20`).

Primitive : pss zero constant refresh
Technique : C360: Proactive Secret Sharing (PSS) Missing Zero-Constant Refresh Check
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c360_pss_zero_constant_refresh.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c892_shamir_tompa_woll_cheating import G, P, Q


def reconstruct(xs: list[int], ys: list[int], q: int = Q) -> int:
    secret = 0
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        num = 1
        den = 1
        for j, xj in enumerate(xs):
            if i != j:
                num = (num * (-xj)) % q
                den = (den * (xi - xj)) % q
        secret = (secret + yi * num * pow(den, -1, q)) % q
    return secret


def main():
    rng = seeded_rng(322)
    trials = 20
    xs = [1, 2, 3]
    corrupted_unchecked = 0
    corrupted_vss_c0 = 0

    for _ in range(trials):
        secret = rng.randrange(2, Q - 1)
        coeffs = [secret, rng.randrange(1, Q - 1), rng.randrange(1, Q - 1)]
        ys = [sum(c * pow(x, j, Q) for j, c in enumerate(coeffs)) % Q for x in xs]

        # Malicious refresh polynomial with non-zero constant term d0 != 0
        d0 = rng.randrange(1, Q - 1)
        d_coeffs = [d0, rng.randrange(1, Q - 1), rng.randrange(1, Q - 1)]
        ys_refreshed = [
            (ys[i] + sum(c * pow(xs[i], j, Q) for j, c in enumerate(d_coeffs))) % Q
            for i in range(len(xs))
        ]
        if reconstruct(xs, ys_refreshed) != secret:
            corrupted_unchecked += 1

        # Control: Feldman VSS refresh check requires C_0 = g^{d0} == 1 (mod P)
        c0 = pow(G, d0, P)
        if c0 == 1:
            corrupted_vss_c0 += 1

    assert corrupted_unchecked == trials
    assert corrupted_vss_c0 == 0
    print(f"c360_pss_zero_constant_refresh: corrupted={corrupted_unchecked}/{trials}, vss_c0_ctrl={corrupted_vss_c0}/{trials}")


if __name__ == "__main__":
    main()
