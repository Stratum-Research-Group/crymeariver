#!/usr/bin/env python3
"""
C717: BFV Noise-Budget Overflow Attack
======================================
In BFV, decryption computes round(t * (c0 + c1*s) / q) mod t.
When homomorphic noise |e| >= q / (2*t), decryption overflows
and corrupts the plaintext m.
Control: noise |e| < q / (2*t) decodes m cleanly (0/5).

Primitive : bfv noise budget overflow attack
Technique : C717: BFV Noise-Budget Overflow Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c717_bfv_noise_budget_overflow_attack.py
Control   : noise |e| < q / (2*t) decodes m cleanly (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 65537
T = 16
DELTA = Q // T
NOISE_BUDGET = Q // (2 * T)


def bfv_decode(val: int) -> int:
    return round(val * T / Q) % T


def main() -> dict[str, int]:
    rng = seeded_rng(10717)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m = rng.randrange(0, T)
        ideal = m * DELTA
        e_overflow = rng.randrange(NOISE_BUDGET + 200, DELTA)
        if bfv_decode(ideal + e_overflow) != m:
            recovered += 1

        e_safe = rng.randrange(-(NOISE_BUDGET - 200), NOISE_BUDGET - 200)
        if bfv_decode(ideal + e_safe) != m:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C717 BFV Noise Budget Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
