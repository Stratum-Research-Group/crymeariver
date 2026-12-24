#!/usr/bin/env python3
"""
C1375: Bitcoin Hybrid P-521 + SHRINCS Single-Leg Spend Bypass
=============================================================
Models hybrid Bitcoin PQ-upgrade spending (`anthropics/crypto-notes` 000011):
if a wallet/script accepts an OR-policy (`ecdsa_ok or pq_ok`), an attacker
who breaks ECDSA alone can spend without a valid SHRINCS PQ signature (`5/5`).
Enforcing the AND-policy (`ecdsa_ok and pq_ok`) blocks single-leg spends (`0/5`).

Primitive : bitcoin hybrid shrincs bypass
Technique : C1375: Bitcoin Hybrid P-521 + SHRINCS Single-Leg Spend Bypass
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1375_bitcoin_hybrid_shrincs_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"


def spend_valid(ecdsa_ok: bool, pq_ok: bool, require_both: bool) -> bool:
    return (ecdsa_ok and pq_ok) if require_both else (ecdsa_ok or pq_ok)


def main() -> dict[str, int]:
    rng = seeded_rng(11375)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(8)
        if spend_valid(ecdsa_ok=True, pq_ok=False, require_both=False):
            recovered += 1
        if spend_valid(ecdsa_ok=True, pq_ok=False, require_both=True):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1375 Bitcoin Hybrid SHRINCS Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
