#!/usr/bin/env python3
"""
C731: KyberSlash Non-Constant-Time Division Timing Side-Channel
================================================================
In KyberSlash, variable-time hardware division t // q in compression
leaks operand bit-length, revealing secret-dependent message bits.
Control: Barrett constant-time multiplication (t * M) >> shift has
uniform execution regardless of t (0/5).

Primitive : kyberslash division timing
Technique : C731: KyberSlash Non-Constant-Time Division Timing Side-Channel
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c731_kyberslash_division_timing.py
Control   : Barrett constant-time multiplication (t * M) >> shift has
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329
BARRETT_M = (1 << 24) // Q


def div_timing_cycles(t_val: int, constant_time: bool) -> int:
    if constant_time:
        _ = (t_val * BARRETT_M) >> 24
        return 4  # fixed Barrett mul+shift latency
    return 8 + t_val.bit_length()


def main() -> dict[str, int]:
    rng = seeded_rng(10731)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        t_small = rng.randrange(1, 16)
        t_large = rng.randrange(1024, Q)
        if div_timing_cycles(t_large, constant_time=False) > div_timing_cycles(t_small, constant_time=False):
            recovered += 1
        if div_timing_cycles(t_large, constant_time=True) != div_timing_cycles(t_small, constant_time=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C731 KyberSlash Division Timing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
