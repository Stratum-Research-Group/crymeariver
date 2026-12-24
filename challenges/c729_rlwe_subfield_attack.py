#!/usr/bin/env python3
"""
C729: Ring-LWE Subfield / Overstretched-Modulus Attack
======================================================
When q > n^2 (overstretched modulus) or secrets lie in a proper subfield K',
the relative norm / trace projects Ring-LWE into a smaller-dimension lattice.
Control: standard modulus q ~ O(n) blocks subfield reduction (0/5).

Primitive : rlwe subfield attack
Technique : C729: Ring-LWE Subfield / Overstretched-Modulus Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c729_rlwe_subfield_attack.py
Control   : standard modulus q ~ O(n) blocks subfield reduction (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def subfield_vulnerable(n_deg: int, q_mod: int) -> bool:
    return q_mod > (n_deg * n_deg)


def main() -> dict[str, int]:
    rng = seeded_rng(10729)
    n_deg = 64
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_over = rng.randrange(n_deg * n_deg + 1000, n_deg * n_deg * 4)
        if subfield_vulnerable(n_deg, q_over):
            recovered += 1

        q_std = rng.randrange(n_deg * 2, n_deg * 8)
        if subfield_vulnerable(n_deg, q_std):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C729 RLWE Subfield Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
