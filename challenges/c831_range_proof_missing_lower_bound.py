#!/usr/bin/env python3
"""
C831: ZK Range-Proof Missing Lower-Bound Wrap-Around
====================================================
Checking only x <= MAX without 0 <= x (or bit-length < k) lets
negative/wrapped field elements (P - 1) bypass upper-bound-only checks.
Control: enforcing 0 <= x <= MAX rejects negative/wrapped values (0/5).

Primitive : range proof missing lower bound
Technique : C831: ZK Range-Proof Missing Lower-Bound Wrap-Around
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c831_range_proof_missing_lower_bound.py
Control   : enforcing 0 <= x <= MAX rejects negative/wrapped values (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_VAL = 1000


def main() -> dict[str, int]:
    rng = seeded_rng(10831)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_neg = -rng.randrange(1, 500)
        if x_neg <= MAX_VAL:
            recovered += 1
        if 0 <= x_neg <= MAX_VAL:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C831 Range Proof Lower Bound: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
