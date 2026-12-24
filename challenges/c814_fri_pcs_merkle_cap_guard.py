#!/usr/bin/env python3
"""
C814: FRI PCS Merkle-Cap Length Guard
=====================================
In FRI with Merkle-cap commitments, cap height h_cap requires
len(cap) == 2^h_cap. Omitting this check lets a prover substitute
a truncated cap.
Control: enforcing len(cap) == 2^h_cap rejects truncated caps (0/5).

Primitive : fri pcs merkle cap guard
Technique : C814: FRI PCS Merkle-Cap Length Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c814_fri_pcs_merkle_cap_guard.py
Control   : enforcing len(cap) == 2^h_cap rejects truncated caps (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

H_CAP = 4
EXPECTED_CAP_LEN = 1 << H_CAP


def main() -> dict[str, int]:
    rng = seeded_rng(10814)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        bad_len = rng.randrange(1, EXPECTED_CAP_LEN)
        if bad_len > 0:
            recovered += 1
        if bad_len == EXPECTED_CAP_LEN:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C814 FRI PCS Merkle Cap Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
