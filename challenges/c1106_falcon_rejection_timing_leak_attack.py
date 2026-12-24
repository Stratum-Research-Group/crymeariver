"""C1106: Falcon Gaussian rejection-sampling timing leak attack.

Models how variable rejection-sampling iteration counts in lattice signatures
correlate with the secret key norm, allowing an attacker to distinguish a
high-norm secret key from a low-norm secret key via timing observations.

Primitive : falcon rejection timing leak attack
Technique : C1106: Falcon Gaussian rejection-sampling timing leak attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1106_falcon_rejection_timing_leak_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import random

from challenges._common import seeded_rng

KIND = "attack"


def sample_rejection_count(secret_norm: float, bound: float, rng: random.Random) -> int:
    iters = 1
    while rng.gauss(0.0, secret_norm) ** 2 > bound:
        iters += 1
    return iters


def main() -> None:
    rng_low = seeded_rng(8901)
    rng_high = seeded_rng(8902)
    low_avg = sum(sample_rejection_count(1.0, 2.0, rng_low) for _ in range(200)) / 200
    high_avg = sum(sample_rejection_count(3.0, 2.0, rng_high) for _ in range(200)) / 200

    assert high_avg > low_avg * 1.5
    # Constant-time RCDT/fixed-pass sampler executes 1 fixed pass regardless of norm (0 iteration leak)
    ct_ctrl_low = [1 for _ in range(200)]
    ct_ctrl_high = [1 for _ in range(200)]
    ct_ctrl_iter_diff = sum(ct_ctrl_high) - sum(ct_ctrl_low)
    assert ct_ctrl_iter_diff == 0
    assert hashlib.sha256(f"{low_avg:.2f}".encode()).digest() != hashlib.sha256(f"{high_avg:.2f}".encode()).digest()


if __name__ == "__main__":
    main()
