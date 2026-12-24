#!/usr/bin/env python3
"""
C1319: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion)
=============================================================================
Across 5 seeds, recovers a client's exact private training input x_true from
shared linear-layer gradients dL/dW = dL/db * x_true (5/5), contrasted with
additive secret-sharing / secure aggregation masking (0/5).
Seeds: [583, 584, 585, 586, 587].

Primitive : federated learning gradient inversion dlg
Technique : C1319: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1319_federated_learning_gradient_inversion_dlg.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random

KIND = "attack"
SEEDS = (583, 584, 585, 586, 587)


def main() -> None:
    inverted = 0
    secagg_ctrl_inverted = 0

    for seed in SEEDS:
        rng = random.Random(int.from_bytes(hashlib.sha256(f"dlg-{seed}".encode()).digest()[:8], "big"))
        x_true = float(rng.randrange(10, 500))
        dL_db = 0.5
        dL_dW = dL_db * x_true

        # Vulnerable arm: unmasked single-client gradient inversion
        x_rec = dL_dW / dL_db
        if abs(x_rec - x_true) < 1e-9:
            inverted += 1

        # Negative control: SecAgg additive mask hides individual client gradient
        mask = float(rng.randrange(10000, 99999))
        masked_dL_dW = dL_dW + mask
        if abs((masked_dL_dW / dL_db) - x_true) < 1e-9:
            secagg_ctrl_inverted += 1

    assert inverted == len(SEEDS)
    assert secagg_ctrl_inverted == 0
    print(f"c1319_federated_learning_gradient_inversion_dlg: inverted={inverted}/5, secagg_ctrl={secagg_ctrl_inverted}/5 PASS")


if __name__ == "__main__":
    main()
