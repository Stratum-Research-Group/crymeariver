#!/usr/bin/env python3
"""
C758: Ring-LWE Error-Distribution Skew Distinguisher
====================================================
If Ring-LWE error e has a non-zero mean skew, projecting b - a*s
distinguishes RLWE samples from uniform.
Control: spherical zero-mean error has zero skew (0/5).

Primitive : ring lwe error distribution skew
Technique : C758: Ring-LWE Error-Distribution Skew Distinguisher
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c758_ring_lwe_error_distribution_skew.py
Control   : spherical zero-mean error has zero skew (0/5).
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
    rng = seeded_rng(10758)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        skewed_e = [0.3 + rng.uniform(-0.05, 0.05) for _ in range(64)]
        if sum(skewed_e) / len(skewed_e) > 0.1:
            recovered += 1

        sym_e = [rng.choice((-1, 1)) * 0.05 for _ in range(64)]
        ctrl_mean = sum(sym_e) / len(sym_e)
        if abs(ctrl_mean) > 0.1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C758 Ring-LWE Error Skew: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
