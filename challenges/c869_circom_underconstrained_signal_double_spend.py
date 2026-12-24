#!/usr/bin/env python3
"""
C869: Circom Underconstrained Signal Double-Spend
================================================
Using <-- without a matching === constraint leaves the output signal
unconstrained, letting a malicious prover supply any arbitrary output.
Control: enforcing out == (a * b) mod P rejects forged outputs (0/5).

Primitive : circom underconstrained signal double spend
Technique : C869: Circom Underconstrained Signal Double-Spend
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c869_circom_underconstrained_signal_double_spend.py
Control   : enforcing out == (a * b) mod P rejects forged outputs (0/5).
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


def verify_circom_mul(a: int, b: int, out: int, enforce_constraint: bool) -> bool:
    if not enforce_constraint:
        return 0 <= out < P
    return out == (a * b) % P


def main() -> dict[str, int]:
    seeds = (10818, 10869)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a = rng.randrange(2, P)
            b = rng.randrange(2, P)
            expected_out = (a * b) % P
            forged_out = (expected_out + rng.randrange(1, 1000)) % P
            if verify_circom_mul(a, b, forged_out, enforce_constraint=False):
                recovered += 1
            if verify_circom_mul(a, b, forged_out, enforce_constraint=True):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C869 Circom Double Spend: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
