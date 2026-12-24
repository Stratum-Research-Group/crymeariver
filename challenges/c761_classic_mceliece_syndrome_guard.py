#!/usr/bin/env python3
"""
C761: Classic McEliece Syndrome Weight & Canonical Ciphertext Guard
===================================================================
In Classic McEliece, decapsulation must verify wt(e) == t and H*e^T == C_0.
Omitting the exact Hamming-weight check wt(e) == t lets an attacker submit
low-weight / zero-weight error vectors.
Control: strict wt(e) == t check rejects non-t-weight vectors (0/5).

Primitive : classic mceliece syndrome guard
Technique : C761: Classic McEliece Syndrome Weight & Canonical Ciphertext Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c761_classic_mceliece_syndrome_guard.py
Control   : strict wt(e) == t check rejects non-t-weight vectors (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

T_WEIGHT = 8


def decap_vuln(e_bits: list[int]) -> bool:
    return len(e_bits) == 32


def decap_strict(e_bits: list[int]) -> bool:
    return len(e_bits) == 32 and sum(e_bits) == T_WEIGHT


def main() -> dict[str, int]:
    rng = seeded_rng(10761)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        bad_w = rng.randrange(0, T_WEIGHT)
        e_bad = [1] * bad_w + [0] * (32 - bad_w)
        if decap_vuln(e_bad):
            recovered += 1
        if decap_strict(e_bad):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C761 Classic McEliece Syndrome Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
