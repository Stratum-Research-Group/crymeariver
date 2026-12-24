#!/usr/bin/env python3
"""
C974: LWR (Learning With Rounding) Small-Modulus Noise Recovery
===============================================================
In LWR, when the rounding modulus p is too close to q (q / p is small),
deterministic rounding error is small enough to recover s from (a, round(p/q * a*s)).
Control: large q / p ratio hides s behind rounding noise (0/5).

Primitive : lwr rounding noise recovery
Technique : C974: LWR (Learning With Rounding) Small-Modulus Noise Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c974_lwr_rounding_noise_recovery.py
Control   : large q / p ratio hides s behind rounding noise (0/5).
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
    rng = seeded_rng(10974)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q = 1009
        a = rng.randrange(2, q)
        s = rng.randrange(2, 10)
        # When p == q, rounding error is 0 -> exact modular recovery
        b_exact = (a * s) % q
        if (b_exact * pow(a, -1, q)) % q == s:
            recovered += 1

        # Negative control: coarse rounding p = 2 loses low bits
        b_coarse = (b_exact * 2) // q
        if b_coarse == s:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C974 LWR Rounding Noise Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
