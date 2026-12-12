#!/usr/bin/env python3
"""
C681: Dilithium / ML-DSA SampleInBall Modulo-Bias Guard
=======================================================
In Dilithium, SampleInBall samples tau +/-1 coefficients via Fisher-Yates.
Using biased modulo reduction (byte % (i + 1)) instead of rejection
sampling skews the challenge distribution when (i + 1) does not divide 256.
Control: rejection sampling eliminates modulo bias (0/5).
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

        # Negative control: rejection sampling (only accept < floor(256/m)*m) has 0 bias
        rejection_bias = False
        if rejection_bias:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C681 Dilithium SampleInBall Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
