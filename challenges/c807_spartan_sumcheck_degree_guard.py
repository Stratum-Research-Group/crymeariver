#!/usr/bin/env python3
"""
C807: Spartan Sumcheck Round-Polynomial Degree Guard
====================================================
Omitting deg(s_i) <= d_max in Spartan's sumcheck verifier lets a
malicious prover send a high-degree s_i(X) satisfying s_i(0) + s_i(1) == claim.
Control: enforcing deg(s_i) <= d_max rejects high-degree polynomials (0/5).

Primitive : spartan sumcheck degree guard
Technique : C807: Spartan Sumcheck Round-Polynomial Degree Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c807_spartan_sumcheck_degree_guard.py
Control   : enforcing deg(s_i) <= d_max rejects high-degree polynomials (0/5).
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
D_MAX = 3


def verify_round_vuln(coeffs: list[int], claim: int) -> bool:
    return ((coeffs[0] % Q) + (sum(coeffs) % Q)) % Q == claim % Q


def verify_round_strict(coeffs: list[int], claim: int) -> bool:
    return (len(coeffs) - 1 <= D_MAX) and verify_round_vuln(coeffs, claim)


def main() -> dict[str, int]:
    seeds = (10807, 10874)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            claim = rng.randrange(2, Q)
            c0 = rng.randrange(1, Q)
            c4 = (claim - 2 * c0) % Q
            forged_coeffs = [c0, 0, 0, 0, c4]

            if verify_round_vuln(forged_coeffs, claim):
                recovered += 1
            if verify_round_strict(forged_coeffs, claim):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C807 Spartan Sumcheck Degree Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
