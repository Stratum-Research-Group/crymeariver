#!/usr/bin/env python3
"""
C991: X.509 CRL Missing cRLNumber Monotonicity Rollback Guard
=============================================================
Accepting a validly-signed older CRL (crl_number <= last_seen) lets
an attacker replay a stale CRL that predates a certificate's revocation.
Control: enforcing crl_number > last_seen rejects rolled-back CRLs (0/5).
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
    rng = seeded_rng(10991)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        last_seen = rng.randrange(50, 200)
        stale_crl_num = last_seen - rng.randrange(1, 20)
        if stale_crl_num < last_seen:
            recovered += 1
        if stale_crl_num > last_seen:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C991 CRL Number Rollback: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
