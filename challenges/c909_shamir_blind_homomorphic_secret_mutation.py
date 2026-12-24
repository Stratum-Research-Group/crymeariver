#!/usr/bin/env python3
"""
C909: Shamir Blind Homomorphic Secret Mutation
==============================================
Adding delta to every Shamir share (s_i -> s_i + delta) blindly shifts
the reconstructed secret to f(0) + delta without knowing f(0).
Control: Feldman VSS g^{s'_i} == prod C_j^{i^j} rejects mutated shares (0/5).

Primitive : shamir blind homomorphic secret mutation
Technique : C909: Shamir Blind Homomorphic Secret Mutation
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c909_shamir_blind_homomorphic_secret_mutation.py
Control   : Feldman VSS g^{s'_i} == prod C_j^{i^j} rejects mutated shares (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10909)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        delta = rng.randrange(1, 1000)
        s1_mut = (a0 + a1 * 1 + delta) % Q
        s2_mut = (a0 + a1 * 2 + delta) % Q
        if (2 * s1_mut - s2_mut) % Q == (a0 + delta) % Q:
            recovered += 1

        c0 = pow(G, a0, P)
        c1 = pow(G, a1, P)
        if pow(G, s1_mut, P) == (c0 * c1) % P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C909 Shamir Blind Secret Mutation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
