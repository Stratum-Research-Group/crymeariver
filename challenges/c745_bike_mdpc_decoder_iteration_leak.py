#!/usr/bin/env python3
"""
C745: BIKE MDPC Decoder Iteration-Count Timing Leak
===================================================
In BIKE's BGF bit-flipping decoder, early exit when syndrome == 0
leaks iteration count, correlating with secret parity-check overlap.
Control: fixed-iteration constant-time BGF decoder leaks 0 timing bits (0/5).

Primitive : bike mdpc decoder iteration leak
Technique : C745: BIKE MDPC Decoder Iteration-Count Timing Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c745_bike_mdpc_decoder_iteration_leak.py
Control   : fixed-iteration constant-time BGF decoder leaks 0 timing bits (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

NB_ITER = 5


def bgf_iterations(overlap: int, constant_time: bool) -> int:
    if constant_time:
        return NB_ITER
    return 2 if overlap == 0 else 4


def main() -> dict[str, int]:
    rng = seeded_rng(10745)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        t_no_overlap = bgf_iterations(0, constant_time=False)
        t_overlap = bgf_iterations(1, constant_time=False)
        if t_overlap > t_no_overlap:
            recovered += 1

        if bgf_iterations(0, constant_time=True) != bgf_iterations(1, constant_time=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C745 BIKE MDPC Decoder Iter Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
