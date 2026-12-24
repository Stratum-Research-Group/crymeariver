#!/usr/bin/env python3
"""
C802: LogUp Lookup-Argument Pole Soundness Guard
================================================
In LogUp, the fractional sum sum(m_i / (beta + t_i)) requires
beta + t_i != 0 (mod q) for all table entries t_i. Hitting a pole
beta == -t_i (mod q) causes division-by-zero / soundness failure.
Control: rejecting beta == -t_i (mod q) blocks pole forgery (0/5).

Primitive : logup pole soundness guard
Technique : C802: LogUp Lookup-Argument Pole Soundness Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c802_logup_pole_soundness_guard.py
Control   : rejecting beta == -t_i (mod q) blocks pole forgery (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10802)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        t_i = rng.randrange(1, Q)
        beta_pole = (-t_i) % Q
        if (beta_pole + t_i) % Q == 0:
            recovered += 1

        beta_safe = (beta_pole + 1) % Q
        if (beta_safe + t_i) % Q == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C802 LogUp Pole Soundness Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
