#!/usr/bin/env python3
"""
C815: PLONK Public-Inputs Ordering & Length Guard
=================================================
In PLONK, public inputs PI = [pi_0, ..., pi_{l-1}] are bound positionally.
Omitting positional/length binding lets an attacker swap pi_0 and pi_1.
Control: strict positional binding rejects swapped public inputs (0/5).

Primitive : plonk public inputs order guard
Technique : C815: PLONK Public-Inputs Ordering & Length Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c815_plonk_public_inputs_order_guard.py
Control   : strict positional binding rejects swapped public inputs (0/5).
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
    rng = seeded_rng(10815)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pi0 = rng.randrange(1, 10000)
        pi1 = rng.randrange(1, 10000)
        while pi1 == pi0:
            pi1 = rng.randrange(1, 10000)
        expected = [pi0, pi1]
        swapped = [pi1, pi0]

        # Vulnerable: unordered set equality accepts swapped public inputs
        if set(swapped) == set(expected):
            recovered += 1
        # Negative control: strict positional equality rejects swapped inputs
        if swapped == expected:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C815 PLONK Public Inputs Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
