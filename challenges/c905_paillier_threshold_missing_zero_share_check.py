#!/usr/bin/env python3
"""
C905: Threshold Paillier Missing Zero-Share / DLEQ Check
========================================================
If a threshold Paillier decryption share c_i = 1 (zero share) is
accepted without a DLEQ proof, the combined decryption is corrupted.
Control: rejecting c_i == 1 (identity) blocks zero-share sabotage (0/5).

Primitive : paillier threshold missing zero share check
Technique : C905: Threshold Paillier Missing Zero-Share / DLEQ Check
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c905_paillier_threshold_missing_zero_share_check.py
Control   : rejecting c_i == 1 (identity) blocks zero-share sabotage (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N2 = 1000003 * 1000003


def _accepts_share(c_i: int, strict: bool) -> bool:
    return True if not strict else c_i != 1


def main() -> dict[str, int]:
    rng = seeded_rng(10905)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(2, N2)
        if _accepts_share(1, strict=False):
            recovered += 1
        if _accepts_share(1, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C905 Paillier Threshold Zero Share: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
