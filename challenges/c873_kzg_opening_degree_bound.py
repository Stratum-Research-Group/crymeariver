#!/usr/bin/env python3
"""
C873: KZG Opening Degree-Bound Omission
=======================================
Omitting the shifted-commitment degree check in KZG lets a prover
commit to a degree > d_max polynomial and pass evaluation checks.
Control: enforcing deg <= d_max rejects oversized polynomials (0/5).

Primitive : kzg opening degree bound
Technique : C873: KZG Opening Degree-Bound Omission
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c873_kzg_opening_degree_bound.py
Control   : enforcing deg <= d_max rejects oversized polynomials (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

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
    rng = seeded_rng(10873)
    d_max = 2
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        tau = rng.randrange(2, Q)
        coeffs = [rng.randrange(1, Q) for _ in range(4)]  # degree 3 > d_max
        z = rng.randrange(2, Q)
        while z == tau:
            z = rng.randrange(2, Q)
        y = poly_eval(coeffs, z)
        comm = pow(G, poly_eval(coeffs, tau), P)
        q_val = ((poly_eval(coeffs, tau) - y) * pow((tau - z) % Q, -1, Q)) % Q
        pi = pow(G, q_val, P)

        kzg_ok = pow(pi, (tau - z) % Q, P) == (comm * pow(G, (-y) % Q, P)) % P
        if kzg_ok:
            recovered += 1
        if kzg_ok and (len(coeffs) - 1 <= d_max):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C873 KZG Opening Degree Bound: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
