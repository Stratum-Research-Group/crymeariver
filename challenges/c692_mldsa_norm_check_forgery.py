#!/usr/bin/env python3
"""
C692: ML-DSA (Dilithium) Infinity-Norm Check Omission Forgery
==============================================================
In ML-DSA, verification must check both A*z - c*t == w (mod q) AND
||z||_inf < gamma_1 - beta. Omitting the infinity-norm bound lets an
attacker solve the linear equation mod q for an oversized z.
Control: strict ||z||_inf < gamma_1 - beta rejects oversized z (0/5).

Primitive : mldsa norm check forgery
Technique : C692: ML-DSA (Dilithium) Infinity-Norm Check Omission Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c692_mldsa_norm_check_forgery.py
Control   : strict ||z||_inf < gamma_1 - beta rejects oversized z (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 8380417
BOUND = 1 << 17


def verify_vuln(z: int, a: int, target: int) -> bool:
    return (a * z) % Q == target % Q


def verify_strict(z: int, a: int, target: int) -> bool:
    if (a * z) % Q != target % Q:
        return False
    return abs(z) < BOUND


def main() -> dict[str, int]:
    rng = seeded_rng(10692)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(2, Q)
        target = rng.randrange(2, Q)
        z_forged = (target * pow(a, -1, Q)) % Q
        while z_forged < BOUND:
            a = rng.randrange(2, Q)
            z_forged = (target * pow(a, -1, Q)) % Q

        if verify_vuln(z_forged, a, target):
            recovered += 1
        if verify_strict(z_forged, a, target):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C692 ML-DSA Norm Check Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
