#!/usr/bin/env python3
"""
C858: Groth16 Rerandomisation Malleability (r*A, r^{-1}*B, C)
=============================================================
Given a valid Groth16 proof (A, B, C), rescaling A' = r*A, B' = r^{-1}*B
for any r != 1 produces a distinct proof that still satisfies e(A', B') == e(A, B).
Control: strict proof-tuple pinning rejects rescaled proofs (0/5).

Primitive : groth16 rerandomisation malleability
Technique : C858: Groth16 Rerandomisation Malleability (r*A, r^{-1}*B, C)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c858_groth16_rerandomisation_malleability.py
Control   : strict proof-tuple pinning rejects rescaled proofs (0/5).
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


def main() -> dict[str, int]:
    seeds = (10851, 10858)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a = rng.randrange(2, Q)
            b = rng.randrange(2, Q)
            r = rng.randrange(2, Q)
            a_prime = (a * r) % Q
            b_prime = (b * pow(r, -1, Q)) % Q

            if (a_prime, b_prime) != (a, b) and (a_prime * b_prime) % Q == (a * b) % Q:
                recovered += 1
            if (a_prime, b_prime) == (a, b):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C858 Groth16 Rerandomisation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
