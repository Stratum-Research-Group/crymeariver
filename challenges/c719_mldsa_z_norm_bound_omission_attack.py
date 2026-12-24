#!/usr/bin/env python3
"""
C719: ML-DSA z-Norm Bound Omission Attack
=========================================
Omitting ||z||_inf < gamma_1 - beta in ML-DSA.Verify lets an attacker
solve A*z == target (mod q) for an oversized z.
Control: strict ||z||_inf < gamma_1 - beta rejects oversized z (0/5).

Primitive : mldsa z norm bound omission attack
Technique : C719: ML-DSA z-Norm Bound Omission Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c719_mldsa_z_norm_bound_omission_attack.py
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
    return (a * z) % Q == target % Q and abs(z) < BOUND


def main() -> dict[str, int]:
    seeds = (10719, 10735)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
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
    print(f"C719 ML-DSA z-Norm Bound Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
