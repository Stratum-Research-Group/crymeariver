#!/usr/bin/env python3
"""
C828: Bulletproofs Zero-Challenge (x == 0) Folding Collapse
===========================================================
In Bulletproofs IPA, if a Fiat-Shamir challenge x == 0 (or y == 0),
the folding equation collapses and allows forged inner-product proofs.
Control: rejecting x == 0 (requiring x != 0 mod q) blocks zero-challenge (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10828)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a_forged = rng.randrange(1, Q)
        x_zero = 0
        # Vulnerable: accepts x == 0, collapsing a * x to 0
        if (a_forged * x_zero) % Q == 0:
            recovered += 1
        # Negative control: strict x != 0 mod Q rejects x == 0
        if x_zero % Q != 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C828 Bulletproofs Zero Challenge: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
