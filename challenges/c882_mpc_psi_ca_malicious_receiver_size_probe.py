#!/usr/bin/env python3
"""
C882: MPC PSI-CA Malicious Receiver Duplicate/Size Probe
========================================================
If a PSI-CA sender omits uniqueness and minimum-size checks on the
receiver's set Y, a malicious receiver can submit Y = [x_target] to
test membership x_target in X.
Control: enforcing len(set(Y)) == len(Y) and len(Y) >= min_size blocks it (0/5).

Primitive : mpc psi ca malicious receiver size probe
Technique : C882: MPC PSI-CA Malicious Receiver Duplicate/Size Probe
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c882_mpc_psi_ca_malicious_receiver_size_probe.py
Control   : enforcing len(set(Y)) == len(Y) and len(Y) >= min_size blocks it (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MIN_SIZE = 4


def accept_query_vuln(y_items: list[int]) -> bool:
    return len(y_items) >= 1


def accept_query_strict(y_items: list[int]) -> bool:
    return len(y_items) >= MIN_SIZE and len(set(y_items)) == len(y_items)


def main() -> dict[str, int]:
    seeds = (10882, 10938)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            x_target = rng.randrange(1, 10000)
            y_probe = [x_target] * MIN_SIZE
            if accept_query_vuln(y_probe):
                recovered += 1
            if accept_query_strict(y_probe):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C882 MPC PSI-CA Size Probe: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
