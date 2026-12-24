#!/usr/bin/env python3
"""
C672: HAWK Lattice Signature Gram-Norm Bound Guard
==================================================
In HAWK, a valid signature must satisfy both the modular lattice
congruence and the Gram-matrix l2 norm bound ||w||_2^2 <= beta^2.
Omitting the l2 norm check lets an attacker forge trivial large-norm vectors.
Control: strict Gram-norm check rejects oversized vectors (0/5).

Primitive : hawk gram norm guard
Technique : C672: HAWK Lattice Signature Gram-Norm Bound Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c672_hawk_gram_norm_guard.py
Control   : strict Gram-norm check rejects oversized vectors (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 12289
BETA_SQ = 500


def verify_vuln(vec: list[int], target_sum: int) -> bool:
    return sum(vec) % Q == target_sum % Q


def verify_strict(vec: list[int], target_sum: int) -> bool:
    if sum(vec) % Q != target_sum % Q:
        return False
    return sum(x * x for x in vec) <= BETA_SQ


def main() -> dict[str, int]:
    rng = seeded_rng(10672)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        target = rng.randrange(100, Q)
        # Trivial large-norm forgery: [target, 0, 0, 0]
        forged_vec = [target, 0, 0, 0]
        if verify_vuln(forged_vec, target):
            recovered += 1
        if verify_strict(forged_vec, target):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C672 HAWK Gram Norm Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
