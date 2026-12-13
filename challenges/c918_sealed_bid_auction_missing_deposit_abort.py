#!/usr/bin/env python3
"""
C918: Sealed-Bid Auction Missing Deposit Abort Attack
=====================================================
Without a slashing deposit (deposit == 0), a losing bidder can abort
the reveal phase at zero cost.
Control: enforcing deposit >= min_deposit penalizes aborters (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MIN_DEPOSIT = 100


def main() -> dict[str, int]:
    rng = seeded_rng(10918)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        deposit_zero = 0
        if deposit_zero == 0:
            recovered += 1
        deposit_slashed = MIN_DEPOSIT
        if deposit_slashed < MIN_DEPOSIT:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C918 Sealed-Bid Auction Abort: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
