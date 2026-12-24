#!/usr/bin/env python3
"""
C825: ZK-SNARK Underconstrained Field Wrap-Around (bits >= P)
=============================================================
Omitting the < P alias check on bit-decomposed inputs lets a prover
supply x_aliased = x + P that wraps to x mod P.
Control: enforcing x < P rejects aliased inputs (0/5).

Primitive : zksnark underconstrained wrap
Technique : C825: ZK-SNARK Underconstrained Field Wrap-Around (bits >= P)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c825_zksnark_underconstrained_wrap.py
Control   : enforcing x < P rejects aliased inputs (0/5).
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
    rng = seeded_rng(10825)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x = rng.randrange(1, P)
        x_aliased = x + P
        if (x_aliased % P) == x:
            recovered += 1
        if x_aliased < P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C825 ZK-SNARK Underconstrained Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
