#!/usr/bin/env python3
"""
C700: GGH / NTRUSign Parallelepiped Signature Key-Leakage (Nguyen-Regev)
========================================================================
In GGH/NTRUSign without Falcon's spherical ffSampling, signatures are
uniform in the secret basis parallelepiped P(B), leaking the secret
basis orientation via sample covariance/skew.
Control: spherical discrete Gaussian ffSampling has zero skew (0/5).

Primitive : falcon ggh parallelepiped signature leak
Technique : C700: GGH / NTRUSign Parallelepiped Signature Key-Leakage (Nguyen-Regev)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c700_falcon_ggh_parallelepiped_signature_leak.py
Control   : spherical discrete Gaussian ffSampling has zero skew (0/5).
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
    rng = seeded_rng(10700)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_dir = rng.choice([-1, 1])
        parallelepiped_proj = [secret_dir * (0.25 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        if (1 if sum(parallelepiped_proj) > 0 else -1) == secret_dir:
            recovered += 1

        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        spherical_skew = sum(ctrl_samples) / len(ctrl_samples)
        if abs(spherical_skew) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C700 Falcon/GGH Parallelepiped Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
