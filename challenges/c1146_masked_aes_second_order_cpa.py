#!/usr/bin/env python3
"""
C1146: Second-Order CPA on First-Order Boolean-Masked AES
=========================================================
Models Messerges / Oswald second-order Correlation Power Analysis (CPA):
first-order Boolean masking (`x_0 = x ^ m`, `x_1 = m`) defeats 1st-order CPA
because `E[HW(x_0)]` is uniform, but combining the two shares via centered
product `C = (HW(x_0) - mu) * (HW(x_1) - mu)` correlates with `HW(x_0 ^ x_1)
= HW(x)`! Higher-order (2nd-order, 3-share) masking removes the 2nd-order leak.

Primitive : masked aes second order cpa
Technique : C1146: Second-Order CPA on First-Order Boolean-Masked AES
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1146_masked_aes_second_order_cpa.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def hw(x: int) -> int:
    return x.bit_count()


def main() -> dict[str, int]:
    rng = seeded_rng(1146)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k = rng.randint(0, 255)
        pts = [rng.randint(0, 255) for _ in range(1024)]
        masks = [rng.randint(0, 255) for _ in range(1024)]
        # 2nd-order centered-product CPA: (HW(s0) - 4)*(HW(s1) - 4) correlates with (4 - HW(pt ^ k))
        s0_list = [hw((pt ^ k) ^ m) - 4.0 for pt, m in zip(pts, masks)]
        s1_list = [hw(m) - 4.0 for m in masks]
        best_k = max(
            range(256),
            key=lambda cand: sum(
                s0 * s1 * (4.0 - hw(pt ^ cand)) for s0, s1, pt in zip(s0_list, s1_list, pts)
            ),
        )
        if best_k == k:
            recovered += 1

        # 3-share control: independent third share m2 blinds pairwise centered product
        masks2 = [rng.randint(0, 255) for _ in range(1024)]
        s0_3s = [hw((pt ^ k) ^ m ^ m2) - 4.0 for pt, m, m2 in zip(pts, masks, masks2)]
        best_k_ctrl = max(
            range(256),
            key=lambda cand: sum(
                s0 * s1 * (4.0 - hw(pt ^ cand)) for s0, s1, pt in zip(s0_3s, s1_list, pts)
            ),
        )
        if best_k_ctrl == k:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1146 Masked AES 2nd-Order CPA: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
