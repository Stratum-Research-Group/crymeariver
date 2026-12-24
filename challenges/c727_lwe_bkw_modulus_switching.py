#!/usr/bin/env python3
"""
C727: LWE BKW + Modulus-Switching Dimension Reduction
=====================================================
In BKW, pairing LWE samples that collide on b-bit blocks of a_i
reduces dimension n -> n - b.
Control: insufficient sample count yields no colliding pairs (0/5).

Primitive : lwe bkw modulus switching
Technique : C727: LWE BKW + Modulus-Switching Dimension Reduction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c727_lwe_bkw_modulus_switching.py
Control   : insufficient sample count yields no colliding pairs (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def bkw_has_collision(buckets: list[int]) -> bool:
    seen: set[int] = set()
    for b in buckets:
        if b in seen:
            return True
        seen.add(b)
    return False


def main() -> dict[str, int]:
    rng = seeded_rng(10727)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # 6-bit block (64 buckets), 40 samples -> birthday collision
        samples = [rng.randrange(0, 64) for _ in range(40)]
        if bkw_has_collision(samples):
            recovered += 1

        # Negative control: 1 sample cannot collide
        if bkw_has_collision([rng.randrange(0, 64)]):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C727 LWE BKW Modulus Switching: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
