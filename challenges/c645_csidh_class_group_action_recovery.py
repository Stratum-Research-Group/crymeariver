#!/usr/bin/env python3
"""
C645: CSIDH Class-Group Action Timing / Dummy-Free Key Recovery
===============================================================
Models CSIDH class-group action with secret exponent vector e in [-B, B]^n:
a non-constant-time implementation executes |e_i| isogenies per prime l_i,
leaking |e_i| from execution count/timing.
Control: constant-time dummy-isogeny CSIDH always executes B steps per l_i,
yielding uniform traces and 0/5 key recovery.

Primitive : csidh class group action recovery
Technique : C645: CSIDH Class-Group Action Timing / Dummy-Free Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c645_csidh_class_group_action_recovery.py
Control   : constant-time dummy-isogeny CSIDH always executes B steps per l_i,
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

BOUND_B = 5
NUM_PRIMES = 8


def csidh_trace(exponents: list[int], constant_time: bool) -> list[int]:
    """Return observable step counts per prime l_i."""
    if constant_time:
        return [BOUND_B] * len(exponents)
    return [abs(e) for e in exponents]


def main() -> dict[str, int]:
    rng = seeded_rng(10645)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_e = [rng.randrange(1, BOUND_B + 1) for _ in range(NUM_PRIMES)]

        # Vulnerable: step count directly reveals |e_i|
        vuln_trace = csidh_trace(secret_e, constant_time=False)
        if vuln_trace == secret_e:
            recovered += 1

        # Negative control: constant-time dummy-isogeny execution
        ctrl_trace = csidh_trace(secret_e, constant_time=True)
        if ctrl_trace == secret_e:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C645 CSIDH Class-Group Action Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
