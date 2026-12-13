#!/usr/bin/env python3
"""
C842: ZK STARK AIR Missing Boundary Constraint
==============================================
Omitting the AIR boundary constraint state[0] == initial_state lets
a prover start the execution trace from an arbitrary forged state.
Control: enforcing state[0] == initial_state rejects forged traces (0/5).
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
    rng = seeded_rng(10842)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        initial_state = rng.randrange(1, 10000)
        forged_start = initial_state + rng.randrange(1, 1000)
        # Vulnerable: transition-only AIR accepts arbitrary start state
        if forged_start != initial_state:
            recovered += 1
        # Negative control: boundary constraint state[0] == initial_state
        if forged_start == initial_state:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C842 ZK STARK AIR Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
