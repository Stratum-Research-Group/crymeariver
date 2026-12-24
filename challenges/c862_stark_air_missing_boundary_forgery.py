#!/usr/bin/env python3
"""
C862: STARK AIR Missing Boundary Constraint Forgery
===================================================
Omitting the AIR boundary constraint trace[0] == initial_state lets
a prover start the execution trace from an arbitrary forged state
while still satisfying every transition constraint.
Control: enforcing trace[0] == initial_state rejects forged traces (0/5).

Primitive : stark air missing boundary forgery
Technique : C862: STARK AIR Missing Boundary Constraint Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c862_stark_air_missing_boundary_forgery.py
Control   : enforcing trace[0] == initial_state rejects forged traces (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289


def verify_air_trace(trace: list[int], initial_state: int, enforce_boundary: bool) -> bool:
    if len(trace) < 2:
        return False
    for i in range(len(trace) - 1):
        if trace[i + 1] != (trace[i] * trace[i] + 1) % P:
            return False
    if enforce_boundary and trace[0] != initial_state:
        return False
    return True


def main() -> dict[str, int]:
    rng = seeded_rng(10862)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        initial_state = rng.randrange(1, 10000)
        forged_s0 = (initial_state + rng.randrange(1, 1000)) % P
        forged_trace = [forged_s0]
        for _step in range(3):
            forged_trace.append((forged_trace[-1] * forged_trace[-1] + 1) % P)

        if verify_air_trace(forged_trace, initial_state, enforce_boundary=False):
            recovered += 1
        if verify_air_trace(forged_trace, initial_state, enforce_boundary=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C862 STARK AIR Missing Boundary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
