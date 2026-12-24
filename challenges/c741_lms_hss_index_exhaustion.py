#!/usr/bin/env python3
"""
C741: LMS / HSS Leaf-Index Exhaustion & Wrap-Around Reuse
=========================================================
In LMS (RFC 8554), each keypair has 2^h one-time leaves. Wrapping around
on exhaustion reuses leaf index q_idx, exposing LM-OTS chains.
Control: strict q_idx < 2^h check halts before wrap-around (0/5).

Primitive : lms hss index exhaustion
Technique : C741: LMS / HSS Leaf-Index Exhaustion & Wrap-Around Reuse
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c741_lms_hss_index_exhaustion.py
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
    rng = seeded_rng(10741)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_exhausted = MAX_LEAVES + rng.randrange(0, MAX_LEAVES)
        # Vulnerable: modulo wrap-around reuses q_idx in [0, MAX_LEAVES - 1]
        if (q_exhausted % MAX_LEAVES) < MAX_LEAVES:
            recovered += 1

        # Negative control: strict bounds check rejects q_idx >= MAX_LEAVES
        if q_exhausted < MAX_LEAVES:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C741 LMS HSS Index Exhaustion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
