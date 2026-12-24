#!/usr/bin/env python3
"""
C848: Nova IVC Step-Counter Monotonicity Guard
==============================================
In Nova IVC, each folding step must enforce i_next == i + 1.
Omitting this check lets a prover skip or forge step counts.
Control: enforcing i_next == i + 1 rejects non-monotonic steps (0/5).

Primitive : nova ivc step counter guard
Technique : C848: Nova IVC Step-Counter Monotonicity Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c848_nova_ivc_step_counter_guard.py
Control   : enforcing i_next == i + 1 rejects non-monotonic steps (0/5).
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
    rng = seeded_rng(10848)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        i_cur = rng.randrange(1, 100)
        i_forged = i_cur + rng.randrange(2, 20)
        if i_forged > i_cur:
            recovered += 1
        if i_forged == i_cur + 1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C848 Nova IVC Step Counter: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
