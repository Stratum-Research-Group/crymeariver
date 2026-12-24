#!/usr/bin/env python3
"""
C819: Halo2 Advice-Cell Selector-Gate Omission
==============================================
In Halo2, when selector q_enable == 0 on a row, the advice cell is
unconstrained, letting a malicious prover inject arbitrary values.
Control: enabling q_enable == 1 enforces the gate constraint (0/5).

Primitive : halo2 advice unconstrained cell
Technique : C819: Halo2 Advice-Cell Selector-Gate Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c819_halo2_advice_unconstrained_cell.py
Control   : enabling q_enable == 1 enforces the gate constraint (0/5).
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


def gate_satisfied(q_enable: int, a: int, b: int, c: int) -> bool:
    return (q_enable * (a + b - c)) % P == 0


def main() -> dict[str, int]:
    seeds = (10819, 10861)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a = rng.randrange(1, P)
            b = rng.randrange(1, P)
            c_forged = (a + b + 1) % P

            if gate_satisfied(0, a, b, c_forged):
                recovered += 1
            if gate_satisfied(1, a, b, c_forged):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C819 Halo2 Advice Unconstrained: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
