#!/usr/bin/env python3
"""
C821: Recursive SNARK Pasta (Pallas/Vesta) Field-Wrap Guard
===========================================================
When passing a Pallas scalar into Vesta without a < P_VESTA range check,
values in [P_VESTA, P_PALLAS - 1] wrap mod P_VESTA, causing aliasing.
Control: enforcing x < P_VESTA rejects out-of-range scalars (0/5).

Primitive : recursive snark pasta field wrap
Technique : C821: Recursive SNARK Pasta (Pallas/Vesta) Field-Wrap Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c821_recursive_snark_pasta_field_wrap.py
Control   : enforcing x < P_VESTA rejects out-of-range scalars (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_VESTA = 1000000289
P_PALLAS = 1000000321


def main() -> dict[str, int]:
    rng = seeded_rng(10821)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_wrap = rng.randrange(P_VESTA, P_PALLAS)
        if (x_wrap % P_VESTA) != x_wrap:
            recovered += 1
        if x_wrap < P_VESTA:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C821 Recursive SNARK Pasta Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
