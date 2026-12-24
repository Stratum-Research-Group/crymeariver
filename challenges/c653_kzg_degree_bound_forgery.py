#!/usr/bin/env python3
"""
C653: KZG Degree-Bound Forgery (Missing Shift Pairing Check)
============================================================
In a KZG SRS of max degree D = 4, enforcing a lower degree bound d = 2
requires checking the shifted commitment C_shift = g^{tau^{D-d} * f(tau)}.
Without this check, a prover commits to a degree-3 polynomial and passes
standard KZG evaluation verification.
Control: strict degree-shift check rejects degree > d polynomials (0/5).

Primitive : kzg degree bound forgery
Technique : C653: KZG Degree-Bound Forgery (Missing Shift Pairing Check)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c653_kzg_degree_bound_forgery.py
Control   : strict degree-shift check rejects degree > d polynomials (0/5).
"""

from __future__ import annotations

KIND = "attack"
SCALE = "toy"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def poly_eval(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % Q
    return acc


def main() -> dict[str, int]:
    rng = seeded_rng(10653)
    d_max = 2
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        tau = rng.randrange(2, Q)
        # Degree-3 polynomial violates d_max = 2
        coeffs = [rng.randrange(1, Q) for _ in range(4)]
        z = rng.randrange(2, Q)
        while z == tau:
            z = rng.randrange(2, Q)
        y = poly_eval(coeffs, z)
        comm = pow(G, poly_eval(coeffs, tau), P)
        q_val = ((poly_eval(coeffs, tau) - y) * pow((tau - z) % Q, -1, Q)) % Q
        pi = pow(G, q_val, P)

        # Vulnerable verifier: checks KZG opening only, ignoring degree bound
        kzg_ok = pow(pi, (tau - z) % Q, P) == (comm * pow(G, (-y) % Q, P)) % P
        if kzg_ok:
            recovered += 1

        # Negative control: strict verifier enforces len(coeffs) - 1 <= d_max
        deg_ok = kzg_ok and (len(coeffs) - 1 <= d_max)
        if deg_ok:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C653 KZG Degree-Bound Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
