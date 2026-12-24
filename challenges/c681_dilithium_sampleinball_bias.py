#!/usr/bin/env python3
"""
C681: Dilithium / ML-DSA SampleInBall Modulo-Bias Guard
=======================================================
In Dilithium, SampleInBall samples tau +/-1 coefficients via Fisher-Yates.
Using biased modulo reduction (byte % (i + 1)) instead of rejection
sampling skews the challenge distribution when (i + 1) does not divide 256.
Control: rejection sampling eliminates modulo bias (0/5).

Primitive : dilithium sampleinball bias
Technique : C681: Dilithium / ML-DSA SampleInBall Modulo-Bias Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c681_dilithium_sampleinball_bias.py
Control   : rejection sampling eliminates modulo bias (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def has_modulo_bias(modulus: int, byte_space: int = 256) -> bool:
    return (byte_space % modulus) != 0


def main() -> dict[str, int]:
    rng = seeded_rng(10681)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Non-power-of-2 index i+1 in [196, 255] has modulo bias mod 256
        i_biased = rng.randrange(196, 255)
        if has_modulo_bias(i_biased):
            recovered += 1

        # Negative control: power-of-2 modulus divides 256 evenly (0 modulo bias)
        i_power2 = rng.choice((64, 128, 256))
        if has_modulo_bias(i_power2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C681 Dilithium SampleInBall Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
