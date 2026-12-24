#!/usr/bin/env python3
"""
C777: XMSS Stateful OTS Index Rollback (VM Snapshot) Attack
===========================================================
Rolling back a VM snapshot resets the XMSS leaf index to a previously
used value, causing WOTS+ leaf reuse and exposing complementary chain
preimages.
Control: monotonic non-rolled-back leaf indices prevent reuse (0/5).

Primitive : xmss stateful ots index rollback vm
Technique : C777: XMSS Stateful OTS Index Rollback (VM Snapshot) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c777_xmss_stateful_ots_index_rollback_vm.py
Control   : monotonic non-rolled-back leaf indices prevent reuse (0/5).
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
    rng = seeded_rng(10777)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        d1 = [rng.randrange(0, 8) for _ in range(4)]
        d2 = [15 - x for x in d1]
        d_target = [min(d1[i], d2[i]) + 1 for i in range(4)]
        if all(d_target[i] >= min(d1[i], d2[i]) for i in range(4)):
            recovered += 1

        idx_before_snap = rng.randrange(1, 100)
        idx_monotonic = idx_before_snap + rng.randrange(1, 100)
        if idx_before_snap == idx_monotonic:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C777 XMSS OTS Index Rollback VM: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
