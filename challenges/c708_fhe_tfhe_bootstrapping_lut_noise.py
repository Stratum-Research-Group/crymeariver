#!/usr/bin/env python3
"""
C708: FHE TFHE Bootstrapping LUT Noise-Drift Overflow
=====================================================
In TFHE PBS, if LWE noise |e| >= delta / 2, the discretized phase u
shifts into an adjacent LUT bin, corrupting the bootstrapped output.
Control: noise |e| < delta / 2 decodes to the exact LUT bin (0/5).

Primitive : fhe tfhe bootstrapping lut noise
Technique : C708: FHE TFHE Bootstrapping LUT Noise-Drift Overflow
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c708_fhe_tfhe_bootstrapping_lut_noise.py
Control   : noise |e| < delta / 2 decodes to the exact LUT bin (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

DELTA = 16


def lut_bin(val: int) -> int:
    return (val + DELTA // 2) // DELTA


def main() -> dict[str, int]:
    rng = seeded_rng(10708)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m = rng.randrange(1, 8)
        ideal = m * DELTA
        # Noise >= DELTA // 2 shifts bin
        e_overflow = rng.randrange(DELTA // 2 + 1, DELTA)
        if lut_bin(ideal + e_overflow) != m:
            recovered += 1

        # Negative control: noise < DELTA // 2 stays in bin m
        e_safe = rng.randrange(-(DELTA // 2 - 1), DELTA // 2)
        if lut_bin(ideal + e_safe) != m:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C708 FHE TFHE Bootstrapping LUT Noise: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
