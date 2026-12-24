#!/usr/bin/env python3
"""
C881: Proactive Secret Sharing Refresh Non-Zero Constant Term
=============================================================
In Proactive Secret Sharing, share refresh requires h(0) == 0 so that
f(0) + h(0) == f(0). Using h(0) != 0 silently corrupts the shared secret.
Control: enforcing h(0) == 0 preserves f(0) (0/5).

Primitive : secret sharing proactive refresh zero poly
Technique : C881: Proactive Secret Sharing Refresh Non-Zero Constant Term
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c881_secret_sharing_proactive_refresh_zero_poly.py
Control   : enforcing h(0) == 0 preserves f(0) (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    seeds = (10881, 10890)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            secret = rng.randrange(1, Q)
            h0_bad = rng.randrange(1, Q)
            if (secret + h0_bad) % Q != secret:
                recovered += 1

            h0_good = 0
            if (secret + h0_good) % Q != secret:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C881 Secret Sharing Refresh Zero Poly: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
