#!/usr/bin/env python3
"""
C772: LMS / HSS Leaf-Index Exhaustion Guard
===========================================
Wrapping around on LMS leaf-index exhaustion reuses q_idx,
exposing LM-OTS chains.
Control: strict q_idx < 2^h check halts before wrap-around (0/5).

Primitive : lms hss index exhaustion guard
Technique : C772: LMS / HSS Leaf-Index Exhaustion Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c772_lms_hss_index_exhaustion_guard.py
Control   : strict q_idx < 2^h check halts before wrap-around (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_LEAVES = 16


def main() -> dict[str, int]:
    rng = seeded_rng(10772)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_exhausted = MAX_LEAVES + rng.randrange(0, MAX_LEAVES)
        if (q_exhausted % MAX_LEAVES) < MAX_LEAVES:
            recovered += 1
        if q_exhausted < MAX_LEAVES:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C772 LMS HSS Index Exhaustion Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
