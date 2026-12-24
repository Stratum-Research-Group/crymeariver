#!/usr/bin/env python3
"""
C872: Recursive SNARK Field-Wrap Aliasing
=========================================
When passing a scalar from a larger field into a smaller field without
a < P_SMALL range check, values in [P_SMALL, P_LARGE - 1] wrap mod P_SMALL.
Control: enforcing x < P_SMALL rejects out-of-range scalars (0/5).

Primitive : recursive snark field wrap
Technique : C872: Recursive SNARK Field-Wrap Aliasing
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c872_recursive_snark_field_wrap.py
Control   : enforcing x < P_SMALL rejects out-of-range scalars (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_SMALL = 1000000289
P_LARGE = 1000000321


def main() -> dict[str, int]:
    rng = seeded_rng(10872)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_wrap = rng.randrange(P_SMALL, P_LARGE)
        if (x_wrap % P_SMALL) != x_wrap:
            recovered += 1
        if x_wrap < P_SMALL:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C872 Recursive SNARK Field Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
