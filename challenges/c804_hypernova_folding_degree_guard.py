#!/usr/bin/env python3
"""
C804: HyperNova CCS Folding Sumcheck Degree Guard
=================================================
In HyperNova, the sumcheck verifier must enforce deg(s_i) <= d_max
on each round polynomial s_i(X). Omitting the degree bound lets a
malicious prover send a high-degree s_i(X) that satisfies s_i(0) + s_i(1) == claim.
Control: enforcing deg(s_i) <= d_max rejects high-degree round polynomials (0/5).

Primitive : hypernova folding degree guard
Technique : C804: HyperNova CCS Folding Sumcheck Degree Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c804_hypernova_folding_degree_guard.py
Control   : enforcing deg(s_i) <= d_max rejects high-degree round polynomials (0/5).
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
    s0 = coeffs[0] % Q
    s1 = sum(coeffs) % Q
    return (s0 + s1) % Q == claim % Q


def verify_round_strict(coeffs: list[int], claim: int) -> bool:
    if len(coeffs) - 1 > D_MAX:
        return False
    return verify_round_vuln(coeffs, claim)


def main() -> dict[str, int]:
    rng = seeded_rng(10804)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        claim = rng.randrange(2, Q)
        # Degree-4 polynomial (violates D_MAX = 3) with s(0) + s(1) == claim
        c0 = rng.randrange(1, Q)
        c4 = (claim - 2 * c0) % Q
        forged_coeffs = [c0, 0, 0, 0, c4]

        if verify_round_vuln(forged_coeffs, claim):
            recovered += 1
        if verify_round_strict(forged_coeffs, claim):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C804 HyperNova Folding Degree Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
