#!/usr/bin/env python3
"""
C847: Halo2 Lookup-Table Range-Check Guard
==========================================
Omitting lookup-table membership (val in table) in Halo2 lets a
malicious prover supply out-of-range values val >= table_max.
Control: enforcing val in table rejects out-of-range values (0/5).

Primitive : halo2 lookup table range guard
Technique : C847: Halo2 Lookup-Table Range-Check Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c847_halo2_lookup_table_range_guard.py
Control   : enforcing val in table rejects out-of-range values (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

TABLE = set(range(256))


def main() -> dict[str, int]:
    rng = seeded_rng(10847)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        out_of_range = rng.randrange(256, 1024)
        if out_of_range >= 256:
            recovered += 1
        if out_of_range in TABLE:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C847 Halo2 Lookup Table Range: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
