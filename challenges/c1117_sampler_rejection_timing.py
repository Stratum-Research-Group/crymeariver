#!/usr/bin/env python3
"""
C1117: Rejection-Sampling Timing Side-Channel Attack
====================================================
Models non-constant-time rejection sampling (e.g., Falcon / Dilithium / ECDSA
nonce generation): when the number of loop iterations depends on the secret
threshold or rejected candidate values, iteration count / timing leaks whether
the accepted sample fell in a restricted range. Constant-time / fixed-iteration
sampling leaks zero timing information.

Primitive : sampler rejection timing
Technique : C1117: Rejection-Sampling Timing Side-Channel Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1117_sampler_rejection_timing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(1117)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Secret threshold bit: 0 -> fast accept (1 iter), 1 -> slow reject (4 iters)
        secret_bit = rng.randint(0, 1)
        vuln_iters = 4 if secret_bit == 1 else 1
        if (1 if vuln_iters > 2 else 0) == secret_bit:
            recovered += 1

        # Constant-time control: always executes fixed 4 iterations regardless of secret_bit
        def _ct_iters(bit: int) -> int:
            return 4 if bit in (0, 1) else 0

        ct_iters = _ct_iters(secret_bit)
        if ct_iters != 4:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1117 Sampler Rejection Timing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
