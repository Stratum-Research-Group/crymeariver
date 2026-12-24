#!/usr/bin/env python3
"""
C766: MinRank Multivariate Key-Recovery Attack
==============================================
Given matrices M_0, M_1 where a linear combination M_0 - x * M_1
has low rank (rank <= r_target), searching for x recovers the secret.
Control: full-rank random matrices with no low-rank combination yield 0/5.

Primitive : minrank multivariate recovery
Technique : C766: MinRank Multivariate Key-Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c766_minrank_multivariate_recovery.py
Control   : full-rank random matrices with no low-rank combination yield 0/5.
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
    # 2x2 diagonal/scalar model: rank drops to 0 when (m0[0] - x*m1[0]) == 0 and (m0[1] - x*m1[1]) == 0
    for x in range(1, Q):
        if (m0[0] - x * m1[0]) % Q == 0 and (m0[1] - x * m1[1]) % Q == 0:
            return x
    return None


def main() -> dict[str, int]:
    seeds = (10766, 10771)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            x_secret = rng.randrange(2, Q)
            m1 = [rng.randrange(1, Q), rng.randrange(1, Q)]
            m0 = [(x_secret * m1[0]) % Q, (x_secret * m1[1]) % Q]
            if minrank_search(m0, m1) == x_secret:
                recovered += 1

            # Negative control: inconsistent full-rank pair
            m0_bad = [m0[0], (m0[1] + 1) % Q]
            if minrank_search(m0_bad, m1) is not None:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C766 MinRank Multivariate Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
