#!/usr/bin/env python3
"""
C771: Multivariate MinRank Key-Recovery Attack
==============================================
Given matrices M_0, M_1 where M_0 - x * M_1 has low rank,
searching for x recovers the secret.
Control: full-rank inconsistent matrix pair yields 0/5.
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1009


def minrank_search(m0: list[int], m1: list[int]) -> int | None:
    for x in range(1, Q):
        if (m0[0] - x * m1[0]) % Q == 0 and (m0[1] - x * m1[1]) % Q == 0:
            return x
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10771)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_secret = rng.randrange(2, Q)
        m1 = [rng.randrange(1, Q), rng.randrange(1, Q)]
        m0 = [(x_secret * m1[0]) % Q, (x_secret * m1[1]) % Q]
        if minrank_search(m0, m1) == x_secret:
            recovered += 1

        m0_bad = [m0[0], (m0[1] + 1) % Q]
        if minrank_search(m0_bad, m1) is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C771 Multivariate Rank Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
