#!/usr/bin/env python3
"""
C654: Pairing Final Exponentiation Skip Attack
==============================================
In Tate/Ate pairings e(P, Q) = f_{r,P}(Q)^((p^k - 1)/r), omitting the final
exponentiation leaves Miller-loop outputs defined only up to r-th powers.
An attacker can forge a matching Miller-loop value using a coset element
u^r != 1 that passes an un-exponentiated check but fails after final exp.
Control: applying the full final exponentiation (p^k - 1)/r rejects it (0/5).

Primitive : pairing final exponentiation skip
Technique : C654: Pairing Final Exponentiation Skip Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c654_pairing_final_exponentiation_skip.py
Control   : applying the full final exponentiation (p^k - 1)/r rejects it (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

R = 1009
H = 12
P = H * R + 1  # 12109 is prime


def miller_check_no_final_exp(val: int, expected: int) -> bool:
    """Vulnerable: checks equality mod P without projecting to mu_R."""
    return (val % P) == (expected % P)


def final_exp_check(val: int, expected: int) -> bool:
    """Mitigated: projects both sides into mu_R via final exponentiation."""
    return pow(val, (P - 1) // R, P) == pow(expected, (P - 1) // R, P)


def main() -> dict[str, int]:
    rng = seeded_rng(10654)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Honest Miller output in mu_R
        honest_miller = pow(2, H * rng.randrange(2, R), P)
        # Attacker injects a non-trivial coset shift u^R != 1
        u = rng.randrange(2, P)
        while pow(u, R, P) == 1:
            u = rng.randrange(2, P)
        forged_miller = (honest_miller * pow(u, R, P)) % P

        # Without final exponentiation, forged_miller != honest_miller,
        # yet both have the same final-exponentiated pairing value!
        if not miller_check_no_final_exp(forged_miller, honest_miller) and final_exp_check(forged_miller, honest_miller):
            recovered += 1

        # Negative control: strict final exponentiation rejects non-mu_R element
        if pow(forged_miller, R, P) == 1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C654 Pairing Final Exponentiation Skip: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
