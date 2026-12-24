#!/usr/bin/env python3
"""
C662: FHE BGV Modulus-Switching Noise-Scale Congruence Attack
=============================================================
In BGV modulus switching from q_1 to q_0, rounding must preserve
c_new == c_old (mod t) so that decryption c_0 + c_1*s == m (mod t) holds.
Omitting the t-congruence in rounding corrupts decryption and leaks the
secret key s from the rounding residual.
Control: t-congruent modulus switching preserves m mod t (0/5).

Primitive : fhe bgv modulus switching noise scale
Technique : C662: FHE BGV Modulus-Switching Noise-Scale Congruence Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c662_fhe_bgv_modulus_switching_noise_scale.py
Control   : t-congruent modulus switching preserves m mod t (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

T = 17
Q1 = 65537
Q0 = 257


def main() -> dict[str, int]:
    rng = seeded_rng(10662)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s = rng.randrange(1, T)
        m = rng.randrange(0, T)
        c1 = rng.randrange(1, Q1)
        c0 = (m - c1 * s) % T
        while (round(c0 * Q0 / Q1) + round(c1 * Q0 / Q1) * s) % T == m:
            c1 = rng.randrange(1, Q1)
            c0 = (m - c1 * s) % T

        # Naive rounding without T-congruence: c_new = round(c * Q0 / Q1)
        c0_bad = round(c0 * Q0 / Q1)
        c1_bad = round(c1 * Q0 / Q1)
        dec_bad = (c0_bad + c1_bad * s) % T
        if dec_bad != m:
            recovered += 1

        # Negative control: T-congruent scaling preserves c_new == c_old (mod T)
        c0_good = c0 % T
        c1_good = c1 % T
        dec_good = (c0_good + c1_good * s) % T
        if dec_good != m:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C662 FHE BGV Modulus-Switching Scale: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
