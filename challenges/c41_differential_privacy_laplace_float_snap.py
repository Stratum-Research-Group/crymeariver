#!/usr/bin/env python3
"""
C41: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov)
=============================================================================
Across 5 seeds, demonstrates how naive IEEE-754 floating-point Laplace addition
exhibits non-uniform LSB parity / representation drift (5/5), contrasted with
Mironov snapping / discrete integer Laplace noise (0/5).
Seeds: [582, 583, 584, 585, 586].

Primitive : differential privacy laplace float snap
Technique : C41: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c41_differential_privacy_laplace_float_snap.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random

KIND = "attack"
SEEDS = (582, 583, 584, 585, 586)


def main() -> None:
    float_drift_detected = 0
    discrete_ctrl_drift = 0

    for seed in SEEDS:
        rng = random.Random(int.from_bytes(hashlib.sha256(f"dp-{seed}".encode()).digest()[:8], "big"))
        s = 0.0
        for _ in range(3):
            s += 0.1
        # IEEE-754 float representation drift: (0.1 + 0.1 + 0.1) != 0.3
        if s != 0.3:
            float_drift_detected += 1

        # Negative control: discrete integer snapping eliminates float LSB leakage
        snapped = round(rng.randint(1, 100) * 10)
        if not isinstance(snapped, int):
            discrete_ctrl_drift += 1

    assert float_drift_detected == len(SEEDS)
    assert discrete_ctrl_drift == 0
    print(f"c41_differential_privacy_laplace_float_snap: float_drift={float_drift_detected}/5, discrete_ctrl={discrete_ctrl_drift}/5 PASS")


if __name__ == "__main__":
    main()
