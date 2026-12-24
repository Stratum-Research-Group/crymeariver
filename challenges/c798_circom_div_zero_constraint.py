#!/usr/bin/env python3
"""
C798: Circom Division-by-Zero Underconstrained R1CS Gadget
=========================================================
In Circom, constraining only b * q == a without asserting b != 0
lets a malicious prover set a = 0, b = 0, and arbitrary q.
Control: enforcing b != 0 (IsZero(b) == 0) rejects b = 0 (0/5).

Primitive : circom div zero constraint
Technique : C798: Circom Division-by-Zero Underconstrained R1CS Gadget
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c798_circom_div_zero_constraint.py
Control   : enforcing b != 0 (IsZero(b) == 0) rejects b = 0 (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def div_vuln(a: int, b: int, q: int) -> bool:
    return (b * q) % P == a % P


def div_strict(a: int, b: int, q: int) -> bool:
    return b % P != 0 and (b * q) % P == a % P


def main() -> dict[str, int]:
    rng = seeded_rng(10798)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_evil = rng.randrange(1, P)
        if div_vuln(0, 0, q_evil):
            recovered += 1
        if div_strict(0, 0, q_evil):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C798 Circom Div-Zero Constraint: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
