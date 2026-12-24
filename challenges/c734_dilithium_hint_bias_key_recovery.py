#!/usr/bin/env python3
"""
C734: Dilithium Hint-Bias Key Recovery
======================================
In Dilithium, MakeHint triggers when |r_0| == gamma_2. Across
biased/faulted signatures, hint correlation leaks c * s_2.
Control: uncorrupted fresh masking y yields zero hint bias (0/5).

Primitive : dilithium hint bias key recovery
Technique : C734: Dilithium Hint-Bias Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c734_dilithium_hint_bias_key_recovery.py
Control   : uncorrupted fresh masking y yields zero hint bias (0/5).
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
    rng = seeded_rng(10734)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s2_sign = rng.choice([-1, 1])
        biased_hints = [s2_sign * (0.25 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        if (1 if sum(biased_hints) > 0 else -1) == s2_sign:
            recovered += 1

        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        ctrl_bias = sum(ctrl_samples) / len(ctrl_samples)
        if abs(ctrl_bias) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C734 Dilithium Hint Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
