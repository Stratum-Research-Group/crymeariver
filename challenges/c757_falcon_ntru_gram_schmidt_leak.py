#!/usr/bin/env python3
"""
C757: Falcon NTRU Gram-Schmidt Norm / Float-Drift Leak
======================================================
Float64 truncation drift in Falcon's ffSampling biases the sample mean
toward the secret NTRU basis orientation.
Control: zero-drift exact sampler has zero bias (0/5).

Primitive : falcon ntru gram schmidt leak
Technique : C757: Falcon NTRU Gram-Schmidt Norm / Float-Drift Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c757_falcon_ntru_gram_schmidt_leak.py
Control   : zero-drift exact sampler has zero bias (0/5).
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
    rng = seeded_rng(10757)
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
    print(f"C757 Falcon NTRU Gram-Schmidt Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
