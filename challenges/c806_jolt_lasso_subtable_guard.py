#!/usr/bin/env python3
"""
C806: Jolt / Lasso Subtable Chunk Range-Check Guard
===================================================
Omitting the 0 <= c_i < 2^k chunk range check in Jolt/Lasso lets
an attacker forge out-of-range chunks c_i >= 2^k that still sum to target.
Control: enforcing 0 <= c_i < 2^k rejects out-of-range chunks (0/5).

Primitive : jolt lasso subtable guard
Technique : C806: Jolt / Lasso Subtable Chunk Range-Check Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c806_jolt_lasso_subtable_guard.py
Control   : enforcing 0 <= c_i < 2^k rejects out-of-range chunks (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

BASE = 16


def verify_vuln(chunks: list[int], target: int) -> bool:
    return sum(c * (BASE**i) for i, c in enumerate(chunks)) == target


def verify_strict(chunks: list[int], target: int) -> bool:
    return all(0 <= c < BASE for c in chunks) and verify_vuln(chunks, target)


def main() -> dict[str, int]:
    rng = seeded_rng(10806)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        c0 = rng.randrange(0, BASE)
        c1 = rng.randrange(1, BASE)
        target = c0 + c1 * BASE
        forged_chunks = [c0 + BASE, c1 - 1]

        if verify_vuln(forged_chunks, target):
            recovered += 1
        if verify_strict(forged_chunks, target):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C806 Jolt Lasso Subtable Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
