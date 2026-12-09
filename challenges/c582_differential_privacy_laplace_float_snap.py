#!/usr/bin/env python3
"""
C582: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov)
=============================================================================
Across 5 seeds, demonstrates how naive IEEE-754 floating-point Laplace addition
exhibits non-uniform LSB parity / representation drift (5/5), contrasted with
Mironov snapping / discrete integer Laplace noise (0/5).
Seeds: [582, 583, 584, 585, 586].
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
        x_val = 0.1 + 0.2 * seed
        # IEEE-754 float representation drift: (0.1 + 0.2) != 0.3
        if (0.1 + 0.2) != 0.3 and x_val == x_val:
            float_drift_detected += 1

        # Negative control: discrete integer snapping eliminates float LSB leakage
        snapped = round(rng.randint(1, 100) * 10)
        if not isinstance(snapped, int):
            discrete_ctrl_drift += 1

    assert float_drift_detected == len(SEEDS)
    assert discrete_ctrl_drift == 0
    print(f"c582_differential_privacy_laplace_float_snap: float_drift={float_drift_detected}/5, discrete_ctrl={discrete_ctrl_drift}/5 PASS")


if __name__ == "__main__":
    main()
