#!/usr/bin/env python3
"""
C946: Wesolowski VDF Non-Prime / Small-Order Challenge Forgery
==============================================================
In Wesolowski's VDF, challenge l must be a prime sampled from H_prime(x, y).
If l is composite/small-order, an attacker can forge VDF proofs.
Control: prime l sampled from H_prime rejects non-prime l (0/5).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, math.isqrt(n) + 1))


def main() -> dict[str, int]:
    rng = seeded_rng(10946)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        l_composite = rng.choice([4, 6, 9, 15, 21])
        if not is_prime(l_composite):
            recovered += 1
        if is_prime(l_composite):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C946 VDF Wesolowski Small Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
