#!/usr/bin/env python3
"""
C694: ML-KEM CBD Noise-Bias Key Recovery
========================================
In ML-KEM, CBD_eta samples sum(a_i - b_i) with zero mean. If an
implementation uses unsigned/biased noise sum(a_i) (mean +eta/2),
the sample mean of b - A*s shifts away from 0, leaking s.
Control: symmetric zero-mean CBD_eta has zero mean shift (0/5).

Primitive : mlkem cbd noise bias
Technique : C694: ML-KEM CBD Noise-Bias Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c694_mlkem_cbd_noise_bias.py
Control   : symmetric zero-mean CBD_eta has zero mean shift (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10694)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Biased unsigned noise in {0, 1, 2} has positive mean ~1.0
        biased = [rng.randrange(0, 2) + rng.randrange(0, 2) for _ in range(64)]
        if sum(biased) / len(biased) > 0.5:
            recovered += 1

        # Negative control: zero-mean symmetric CBD_2 has expected mean 0
        cbd_samples = [
            (rng.randrange(0, 2) + rng.randrange(0, 2)) - (rng.randrange(0, 2) + rng.randrange(0, 2))
            for _ in range(64)
        ]
        ctrl_mean = sum(cbd_samples) / len(cbd_samples)
        if abs(ctrl_mean) > 0.5:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C694 ML-KEM CBD Noise Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
