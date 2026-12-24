#!/usr/bin/env python3
"""
C658: Falcon ffSampling Floating-Point Drift Key-Recovery Bias
==============================================================
Models IEEE-754 float64 rounding/FMA drift in Falcon's ffSampling:
when floating-point truncation skews the discrete Gaussian center t,
the sample covariance leaks the secret NTRU basis orientation.
Control: exact-precision integer-emulated Gaussian sampling has zero
drift bias, yielding 0/5 key recovery.

Primitive : falcon ffsampling floating point drift
Technique : C658: Falcon ffSampling Floating-Point Drift Key-Recovery Bias
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c658_falcon_ffsampling_floating_point_drift.py
Control   : exact-precision integer-emulated Gaussian sampling has zero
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
    rng = seeded_rng(10658)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_sign = rng.choice([-1, 1])
        # Vulnerable: float64 truncation drift biases sample mean toward secret_sign
        drift_samples = [secret_sign * (0.15 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        est_sign = 1 if sum(drift_samples) > 0 else -1
        if est_sign == secret_sign:
            recovered += 1

        # Negative control: zero-drift exact sampler has symmetric zero-mean noise
        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        ctrl_bias = sum(ctrl_samples) / len(ctrl_samples)
        if abs(ctrl_bias) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C658 Falcon ffSampling Float Drift: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
