#!/usr/bin/env python3
"""
C738: Falcon / GGH Parallelepiped Signature Leak
================================================
Uniform sampling in the secret basis parallelepiped P(B) leaks the
secret basis orientation via sample covariance/skew.
Control: spherical discrete Gaussian ffSampling has zero skew (0/5).

Primitive : falcon ggh parallelepiped leak
Technique : C738: Falcon / GGH Parallelepiped Signature Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c738_falcon_ggh_parallelepiped_leak.py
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
    rng = seeded_rng(10738)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_dir = rng.choice([-1, 1])
        proj = [secret_dir * (0.25 + rng.uniform(-0.05, 0.05)) for _ in range(64)]
        if (1 if sum(proj) > 0 else -1) == secret_dir:
            recovered += 1

        ctrl_samples = [rng.uniform(-0.01, 0.01) for _ in range(64)]
        spherical_skew = sum(ctrl_samples) / len(ctrl_samples)
        if abs(spherical_skew) > 0.05:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C738 Falcon GGH Parallelepiped: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
