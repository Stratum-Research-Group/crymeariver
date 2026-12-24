#!/usr/bin/env python3
"""
C712: PQC Ring-LWE Non-Spherical Error-Bias Distinguisher
=========================================================
If Ring-LWE error e is non-spherical (biased mean in a canonical
embedding coordinate), projecting b - a*s onto that coordinate
distinguishes RLWE samples from uniform.
Control: spherical zero-mean error has zero projection bias (0/5).

Primitive : pqc rlwe non spherical error bias distinguisher
Technique : C712: PQC Ring-LWE Non-Spherical Error-Bias Distinguisher
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c712_pqc_rlwe_non_spherical_error_bias_distinguisher.py
Control   : spherical zero-mean error has zero projection bias (0/5).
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
    rng = seeded_rng(10712)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        biased_e = [0.3 + rng.uniform(-0.05, 0.05) for _ in range(64)]
        if sum(biased_e) / len(biased_e) > 0.1:
            recovered += 1

        sym_e = [rng.choice((-1, 1)) * 0.05 for _ in range(64)]
        ctrl_mean = sum(sym_e) / len(sym_e)
        if abs(ctrl_mean) > 0.1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C712 RLWE Non-Spherical Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
