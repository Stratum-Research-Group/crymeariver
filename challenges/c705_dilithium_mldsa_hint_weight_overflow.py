#!/usr/bin/env python3
"""
C705: Dilithium / ML-DSA Hint-Weight Overflow Guard
===================================================
In ML-DSA, Verify must enforce ||h||_1 <= omega on the hint vector.
Omitting this weight check lets an attacker supply an oversized hint
vector to force UseHint to match w'_1.
Control: strict sum(h) <= omega check rejects oversized hints (0/5).

Primitive : dilithium mldsa hint weight overflow
Technique : C705: Dilithium / ML-DSA Hint-Weight Overflow Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c705_dilithium_mldsa_hint_weight_overflow.py
Control   : strict sum(h) <= omega check rejects oversized hints (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

OMEGA = 80


def verify_hint_vuln(hint_bits: list[int]) -> bool:
    return all(b in (0, 1) for b in hint_bits)


def verify_hint_strict(hint_bits: list[int]) -> bool:
    return all(b in (0, 1) for b in hint_bits) and sum(hint_bits) <= OMEGA


def main() -> dict[str, int]:
    rng = seeded_rng(10705)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        oversized_weight = rng.randrange(OMEGA + 1, OMEGA + 40)
        hint = [1] * oversized_weight + [0] * (256 - oversized_weight)
        if verify_hint_vuln(hint):
            recovered += 1
        if verify_hint_strict(hint):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C705 Dilithium Hint Weight Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
