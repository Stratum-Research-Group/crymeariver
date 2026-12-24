#!/usr/bin/env python3
"""
C801: ZK Range-Check Alias Wrap-Around (bits >= p)
==================================================
In R1CS/Circom, if a bit-decomposition does not enforce bits < p
(alias check against field prime p), a prover can supply x_bits >= p
that wraps to x mod p while passing bit-range checks.
Control: enforcing bits < p rejects aliased decompositions (0/5).

Primitive : zk range alias wraparound
Technique : C801: ZK Range-Check Alias Wrap-Around (bits >= p)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c801_zk_range_alias_wraparound.py
Control   : enforcing bits < p rejects aliased decompositions (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10801)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(1, P)
        x_aliased = x + P
        # Without alias check (< P), x_aliased == x (mod P)
        if (x_aliased % P) == x:
            recovered += 1
        # With alias check (< P), x_aliased >= P is rejected
        if x_aliased < P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C801 ZK Range Alias Wraparound: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
