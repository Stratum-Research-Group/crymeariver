#!/usr/bin/env python3
"""
C925: Shamir Secret Sharing Additive Malleability Attack
========================================================
Models unauthenticated Shamir Secret Sharing: if shareholders add a constant
`delta` to their shares `y_i -> y_i + delta`, Lagrange interpolation at `x = 0`
silently shifts the reconstructed secret `S -> S + delta mod Q`. Adding
Feldman VSS commitments `C_k = g^{a_k} mod P` detects share tampering 100%.

Primitive : shamir additive malleability
Technique : C925: Shamir Secret Sharing Additive Malleability Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c925_shamir_additive_malleability.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SCALE = "toy"
Q = 1000000289
P = 2 * Q + 1
G = 4


def lagrange_0(xs: list[int], ys: list[int]) -> int:
    s = 0
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        num, den = 1, 1
        for j, xj in enumerate(xs):
            if i != j:
                num = (num * (-xj)) % Q
                den = (den * (xi - xj)) % Q
        s = (s + yi * num * pow(den, -1, Q)) % Q
    return s


def main() -> dict[str, int]:
    rng = seeded_rng(10925)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    xs = [1, 2, 3]

    for _ in range(trials):
        secret = rng.randrange(2, Q - 1)
        a1 = rng.randrange(2, Q - 1)
        a2 = rng.randrange(2, Q - 1)
        ys = [(secret + a1 * x + a2 * x * x) % Q for x in xs]
        delta = rng.randrange(1, 1000)
        ys_tampered = [(y + delta) % Q for y in ys]

        if lagrange_0(xs, ys_tampered) == (secret + delta) % Q:
            recovered += 1

        c0, c1, c2 = pow(G, secret, P), pow(G, a1, P), pow(G, a2, P)
        # Feldman VSS check for x=1
        rhs = (c0 * pow(c1, 1, P) * pow(c2, 1, P)) % P
        if pow(G, ys_tampered[0], P) == rhs:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C925 Shamir Additive Malleability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
