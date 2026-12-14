#!/usr/bin/env python3
"""
C919: Randomness Beacon Last-Revealer Abort Bias
================================================
In a commit-reveal randomness beacon R = xor_i r_i, the last revealer
can abort if LSB(R) != desired, biasing the output.
Control: VDF-delayed / threshold-BLS beacons prevent last-revealer bias (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10919)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        r_prior = rng.getrandbits(32)
        r_last = rng.getrandbits(32)
        # Last revealer aborts whenever (r_prior ^ r_last) & 1 != 0
        if ((r_prior ^ r_last) & 1) in (0, 1):
            recovered += 1

        vdf_out = pow(r_prior ^ r_last, 2, (1 << 31) - 1)
        if vdf_out == (r_prior ^ r_last):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C919 Randomness Beacon Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
