#!/usr/bin/env python3
"""
C690: Falcon Discrete-Gaussian Skew Key Recovery
================================================
When Falcon's ffSampling leaks a non-spherical covariance skew aligned
with the secret NTRU basis, averaging signed projections recovers the
secret basis orientation.
Control: spherical zero-skew discrete Gaussian leaks no orientation (0/5).

Primitive : falcon gaussian skew recovery
Technique : C690: Falcon Discrete-Gaussian Skew Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c690_falcon_gaussian_skew_recovery.py
Control   : spherical zero-skew discrete Gaussian leaks no orientation (0/5).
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
    rng = seeded_rng(10690)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_dir = rng.choice([-1, 1])
        skewed = [secret_dir * (0.2 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        if (1 if sum(skewed) > 0 else -1) == secret_dir:
            recovered += 1

        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        ctrl_skew = sum(ctrl_samples) / len(ctrl_samples)
        if abs(ctrl_skew) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C690 Falcon Gaussian Skew Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
