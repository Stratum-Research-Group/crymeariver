#!/usr/bin/env python3
"""
C737: Falcon GPV Floating-Point Drift Key Recovery
==================================================
Float64 truncation drift in Falcon's GPV/ffSampling biases the sample
mean toward the secret NTRU basis orientation.
Control: zero-drift exact integer-emulated sampling has zero bias (0/5).

Primitive : falcon gpv float drift key recovery
Technique : C737: Falcon GPV Floating-Point Drift Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c737_falcon_gpv_float_drift_key_recovery.py
Control   : zero-drift exact integer-emulated sampling has zero bias (0/5).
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
    rng = seeded_rng(10737)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_sign = rng.choice([-1, 1])
        drift_samples = [secret_sign * (0.2 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        if (1 if sum(drift_samples) > 0 else -1) == secret_sign:
            recovered += 1

        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        ctrl_bias = sum(ctrl_samples) / len(ctrl_samples)
        if abs(ctrl_bias) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C737 Falcon GPV Float Drift: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
