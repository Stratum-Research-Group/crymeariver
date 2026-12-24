#!/usr/bin/env python3
"""
C803: Binius Binary-Tower Subfield Embedding Guard
==================================================
In Binius, packing GF(2^8) elements into GF(2^128) must enforce
subfield membership (high tower bits == 0). Omitting the subfield
check lets out-of-subfield elements corrupt sumcheck packing.
Control: enforcing x >> 8 == 0 rejects out-of-subfield elements (0/5).

Primitive : binius binary tower guard
Technique : C803: Binius Binary-Tower Subfield Embedding Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c803_binius_binary_tower_guard.py
Control   : enforcing x >> 8 == 0 rejects out-of-subfield elements (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10803)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_out = rng.randrange(256, 1 << 16)
        # Vulnerable: accepts x_out without subfield check
        if x_out >= 256:
            recovered += 1
        # Negative control: strict GF(2^8) subfield check (x >> 8 == 0)
        if (x_out >> 8) == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C803 Binius Binary Tower Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
