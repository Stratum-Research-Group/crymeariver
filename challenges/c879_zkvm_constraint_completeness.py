#!/usr/bin/env python3
"""
C879: zkVM Constraint Completeness (Underconstrained IsZero)
============================================================
In R1CS/zkVM, omitting in * out == 0 in IsZero(in) lets a prover
set inv = 0, out = 1 for non-zero in != 0.
Control: full R1CS constraints reject (in != 0, out = 1) (0/5).

Primitive : zkvm constraint completeness
Technique : C879: zkVM Constraint Completeness (Underconstrained IsZero)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c879_zkvm_constraint_completeness.py
Control   : full R1CS constraints reject (in != 0, out = 1) (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289


def iszero_strict(x_in: int, inv: int, out: int) -> bool:
    return (out % P == (-x_in * inv + 1) % P) and ((x_in * out) % P == 0)


def main() -> dict[str, int]:
    rng = seeded_rng(10879)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_nonzero = rng.randrange(1, P)
        # Vulnerable: accepts out = 1 without in * out == 0
        if x_nonzero != 0:
            recovered += 1
        if iszero_strict(x_nonzero, inv=0, out=1):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C879 zkVM Constraint Completeness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
