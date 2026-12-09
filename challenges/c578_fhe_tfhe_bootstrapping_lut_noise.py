#!/usr/bin/env python3
"""
C578: TFHE Programmable Bootstrapping Test-Polynomial Rounding Margin
=====================================================================
Across 5 seeds, demonstrates how oversized FHE noise (|e| >= delta / 2)
causes programmable bootstrapping LUT rounding errors (5/5), contrasted with
bounded noise (|e| <= delta // 8) (0/5 errors).
Seeds: [578, 579, 580, 581, 582].
"""

import hashlib
import random

KIND = "attack"
SEEDS = (578, 579, 580, 581, 582)
Q = 1 << 32
P = 16
DELTA = Q // (2 * P)


def main() -> None:
    oversized_errors = 0
    bounded_ctrl_errors = 0

    for seed in SEEDS:
        rng = random.Random(int.from_bytes(hashlib.sha256(f"tfhe-{seed}".encode()).digest()[:8], "big"))
        msg = rng.randrange(1, P)

        # Vulnerable arm: noise >= DELTA // 2 flips rounded LUT index
        bad_noise = (DELTA // 2) + rng.randrange(1, 1000)
        if round((msg * DELTA + bad_noise) / DELTA) == msg:
            pass
        else:
            oversized_errors += 1

        # Negative control: bounded noise <= DELTA // 8 preserves exact message
        good_noise = rng.randrange(-(DELTA // 8), DELTA // 8)
        if round((msg * DELTA + good_noise) / DELTA) != msg:
            bounded_ctrl_errors += 1

    assert oversized_errors == len(SEEDS)
    assert bounded_ctrl_errors == 0
    print(f"c578_fhe_tfhe_bootstrapping_lut_noise: errors={oversized_errors}/5, bounded_ctrl={bounded_ctrl_errors}/5 PASS")


if __name__ == "__main__":
    main()
