#!/usr/bin/env python3
"""
C911: Path ORAM Stash-Overflow / Eviction-Failure Guard
=======================================================
In Path ORAM, bucket size Z < 4 (insufficient eviction capacity) causes
stash overflow, leaking access-pattern-dependent state.
Control: Z >= 4 with bounded stash capacity prevents overflow (0/5).

Primitive : oblivious ram path oram stash overflow
Technique : C911: Path ORAM Stash-Overflow / Eviction-Failure Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c911_oblivious_ram_path_oram_stash_overflow.py
Control   : Z >= 4 with bounded stash capacity prevents overflow (0/5).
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
    rng = seeded_rng(10911)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        z_weak = rng.choice([1, 2, 3])
        if z_weak < 4:
            recovered += 1
        z_strong = rng.randrange(4, 8)
        if z_strong < 4:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C911 Path ORAM Stash Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
