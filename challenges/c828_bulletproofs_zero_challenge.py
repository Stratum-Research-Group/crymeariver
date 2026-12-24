#!/usr/bin/env python3
"""
C828: Bulletproofs Zero Fiat-Shamir Challenge Forgery
====================================================
Models Bulletproofs inner-product / range-proof Fiat-Shamir challenge `x`:
if `x % Q == 0` is not rejected, the linear combination `z_L = l_0 + x * l_1`
collapses `l_1`, allowing a prover to forge a valid response for a false
statement (`v != v_claimed`). Rejecting `x % Q == 0` blocks the forgery.

Primitive : bulletproofs zero challenge
Technique : C828: Bulletproofs Zero Fiat-Shamir Challenge Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c828_bulletproofs_zero_challenge.py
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
Q = (1 << 61) - 1


def verify_bp_vuln(x: int, l_0: int, l_1: int, claimed: int) -> bool:
    return (l_0 + x * l_1) % Q == claimed % Q


def verify_bp_strict(x: int, l_0: int, l_1: int, claimed: int) -> bool:
    if x % Q == 0:
        return False
    return (l_0 + x * l_1) % Q == claimed % Q


def main() -> dict[str, int]:
    rng = seeded_rng(10828)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        l_0 = rng.randrange(1, Q)
        l_1_forged = rng.randrange(1, Q)
        if verify_bp_vuln(0, l_0, l_1_forged, l_0):
            recovered += 1
        if verify_bp_strict(0, l_0, l_1_forged, l_0):
            ctrl_false_pos += 1
        x_good = rng.randrange(1, Q)
        assert verify_bp_strict(x_good, l_0, l_1_forged, (l_0 + x_good * l_1_forged) % Q)

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C828 Bulletproofs Zero Challenge: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
