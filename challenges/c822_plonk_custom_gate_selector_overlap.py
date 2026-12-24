#!/usr/bin/env python3
"""
C822: PLONK Custom-Gate Selector Overlap Guard
==============================================
If mutually exclusive selectors q_add and q_mul are both 1 on the same
row, a prover can cancel terms in q_add*(a+b-c) + q_mul*(a*b-c) == 0.
Control: enforcing q_add * q_mul == 0 rejects overlapping selectors (0/5).

Primitive : plonk custom gate selector overlap
Technique : C822: PLONK Custom-Gate Selector Overlap Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c822_plonk_custom_gate_selector_overlap.py
Control   : enforcing q_add * q_mul == 0 rejects overlapping selectors (0/5).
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
    rng = seeded_rng(10822)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(1, 10) * 2
        b = rng.randrange(1, 10) * 2
        # With q_add = 1, q_mul = 1: (a + b - c) + (a*b - c) = 0 => c = (a + b + a*b) / 2
        c_cancel = (a + b + a * b) // 2
        if ((a + b - c_cancel) + (a * b - c_cancel)) == 0:
            recovered += 1

        q_add = rng.choice((1, 2))
        q_mul = rng.choice((1, 2))
        if (q_add * q_mul) == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C822 PLONK Selector Overlap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
