#!/usr/bin/env python3
"""
C791: ZK Lasso / Jolt Table Decomposition Range-Check Omission
==============================================================
In Lasso/Jolt, a value x is decomposed into k-bit chunks x_i with
0 <= x_i < 2^k. Omitting the chunk range check lets an attacker forge
a decomposition with out-of-range chunks x_i >= 2^k that still sum to x.
Control: enforcing 0 <= x_i < 2^k rejects out-of-range chunks (0/5).

Primitive : zk lasso jolt table decomposition check
Technique : C791: ZK Lasso / Jolt Table Decomposition Range-Check Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c791_zk_lasso_jolt_table_decomposition_check.py
Control   : enforcing 0 <= x_i < 2^k rejects out-of-range chunks (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

K_BITS = 4
BASE = 1 << K_BITS


def verify_decomp_vuln(chunks: list[int], target: int) -> bool:
    return sum(c * (BASE**i) for i, c in enumerate(chunks)) == target


def verify_decomp_strict(chunks: list[int], target: int) -> bool:
    if not all(0 <= c < BASE for c in chunks):
        return False
    return sum(c * (BASE**i) for i, c in enumerate(chunks)) == target


def main() -> dict[str, int]:
    rng = seeded_rng(10791)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        c0 = rng.randrange(0, BASE)
        c1 = rng.randrange(1, BASE)
        target = c0 + c1 * BASE
        # Forge out-of-range chunk: (c0 + BASE, c1 - 1)
        forged_chunks = [c0 + BASE, c1 - 1]

        if verify_decomp_vuln(forged_chunks, target):
            recovered += 1
        if verify_decomp_strict(forged_chunks, target):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C791 ZK Lasso Jolt Decomposition: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
