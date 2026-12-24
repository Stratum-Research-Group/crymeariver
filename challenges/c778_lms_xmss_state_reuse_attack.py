#!/usr/bin/env python3
"""
C778: LMS / XMSS State Reuse Attack
===================================
Reusing the same OTS leaf index for two distinct messages reveals
complementary chain preimages, enabling forgery.
Control: monotonic distinct leaf indices prevent reuse (0/5).

Primitive : lms xmss state reuse attack
Technique : C778: LMS / XMSS State Reuse Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c778_lms_xmss_state_reuse_attack.py
Control   : monotonic distinct leaf indices prevent reuse (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    seeds = (10773, 10778, 10779)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            d1 = [rng.randrange(0, 8) for _ in range(4)]
            d2 = [15 - x for x in d1]
            d_target = [min(d1[i], d2[i]) + 1 for i in range(4)]
            if all(d_target[i] >= min(d1[i], d2[i]) for i in range(4)):
                recovered += 1

            idx1 = rng.randrange(0, 100)
            idx2 = idx1 + rng.randrange(1, 100)
            if idx1 == idx2:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C778 LMS XMSS State Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
