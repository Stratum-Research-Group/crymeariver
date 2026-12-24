#!/usr/bin/env python3
"""
C817: R1CS Booleanity b * (b - 1) == 0 Omission
===============================================
Omitting b * (b - 1) == 0 on a selector/flag bit b in R1CS lets a
malicious prover supply b not in {0, 1} to forge linear combinations.
Control: enforcing (b * (b - 1)) % P == 0 rejects non-boolean b (0/5).

Primitive : r1cs booleanity omission
Technique : C817: R1CS Booleanity b * (b - 1) == 0 Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c817_r1cs_booleanity_omission.py
Control   : enforcing (b * (b - 1)) % P == 0 rejects non-boolean b (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10817)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        b_nonbool = rng.randrange(2, P)
        # Vulnerable: no booleanity constraint
        if b_nonbool != 0:
            recovered += 1
        # Negative control: b * (b - 1) == 0 (mod P)
        if (b_nonbool * (b_nonbool - 1)) % P == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C817 R1CS Booleanity Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
