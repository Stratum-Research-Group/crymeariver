#!/usr/bin/env python3
"""
C670: TFHE Programmable Bootstrapping (PBS) LUT Negacyclic Overflow
===================================================================
In TFHE, the PBS test polynomial in Z[X]/(X^N + 1) is negacyclic:
when the discretized phase u >= N (missing 1-bit MSB padding), the
lookup wraps around with a sign flip: -LUT[u - N] instead of LUT[u].
Control: enforcing 1-bit MSB padding (u < N) prevents negacyclic flip (0/5).

Primitive : tfhe pbs lut overflow
Technique : C670: TFHE Programmable Bootstrapping (PBS) LUT Negacyclic Overflow
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c670_tfhe_pbs_lut_overflow.py
Control   : enforcing 1-bit MSB padding (u < N) prevents negacyclic flip (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 64


def pbs_lookup(lut: list[int], u: int) -> int:
    idx = u % (2 * N)
    if idx >= N:
        return -lut[idx - N]
    return lut[idx]


def main() -> dict[str, int]:
    rng = seeded_rng(10670)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        lut = [rng.randrange(1, 100) for _ in range(N)]
        # Overflow phase u >= N triggers negacyclic sign flip
        u_overflow = N + rng.randrange(0, N)
        val_vuln = pbs_lookup(lut, u_overflow)
        if val_vuln < 0:
            recovered += 1

        # Negative control: 1-bit MSB padding clamps u < N
        u_padded = u_overflow % N
        val_ctrl = pbs_lookup(lut, u_padded)
        if val_ctrl < 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C670 TFHE PBS LUT Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
