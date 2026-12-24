#!/usr/bin/env python3
"""
C792: ZK PLONK Permutation Grand-Product Z(1) == 1 Boundary Omission
=====================================================================
In PLONK, L_1(X) * (Z(X) - 1) == 0 pins Z(1) = 1. Omitting this
boundary check lets a malicious prover set Z(X) = 0 everywhere,
trivially satisfying the recurrence while breaking copy constraints.
Control: enforcing Z(1) == 1 rejects Z(X) = 0 (0/5).

Primitive : zk plonk permutation grand product check
Technique : C792: ZK PLONK Permutation Grand-Product Z(1) == 1 Boundary Omission
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c792_zk_plonk_permutation_grand_product_check.py
Control   : enforcing Z(1) == 1 rejects Z(X) = 0 (0/5).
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


def verify_plonk_vuln(z_vals: list[int], num: int, den: int) -> bool:
    return (z_vals[1] * den) % Q == (z_vals[0] * num) % Q


def verify_plonk_strict(z_vals: list[int], num: int, den: int) -> bool:
    if z_vals[0] % Q != 1:
        return False
    return (z_vals[1] * den) % Q == (z_vals[0] * num) % Q


def main() -> dict[str, int]:
    rng = seeded_rng(10792)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        num = rng.randrange(2, Q)
        den = rng.randrange(2, Q)
        z_zero = [0, 0]

        if verify_plonk_vuln(z_zero, num, den):
            recovered += 1
        if verify_plonk_strict(z_zero, num, den):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C792 ZK PLONK Grand Product: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
