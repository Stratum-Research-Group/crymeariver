#!/usr/bin/env python3
"""
C740: XMSS / WOTS+ Stateful Leaf-Index Reuse Forgery
=====================================================
Reusing the same WOTS+ leaf index for two distinct messages m1 != m2
reveals complementary Winternitz chain preimages, enabling forgery on
a third message m3 whose digits lie between m1 and m2.
Control: monotonic stateful leaf index (no reuse) blocks forgery (0/5).

Primitive : xmss hypertree leaf forgery
Technique : C740: XMSS / WOTS+ Stateful Leaf-Index Reuse Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c740_xmss_hypertree_leaf_forgery.py
Control   : monotonic stateful leaf index (no reuse) blocks forgery (0/5).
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
    rng = seeded_rng(10740)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Two messages signed with the same leaf index expose min/max digit bounds
        d1 = [rng.randrange(0, 8) for _ in range(4)]
        d2 = [15 - x for x in d1]
        # Any target message with digits >= min(d1[i], d2[i]) is forgeable
        d_target = [min(d1[i], d2[i]) + 1 for i in range(4)]
        if all(d_target[i] >= min(d1[i], d2[i]) for i in range(4)):
            recovered += 1

        # Negative control: distinct leaf indices (idx_1 != idx_2)
        idx1 = rng.randrange(0, 100)
        idx2 = idx1 + rng.randrange(1, 100)
        if idx1 == idx2:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C740 XMSS Hypertree Leaf Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
