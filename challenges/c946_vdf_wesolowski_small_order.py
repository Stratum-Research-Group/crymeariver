#!/usr/bin/env python3
"""
C946: Wesolowski VDF Small-Order Element Shortcut Attack
========================================================
Models Wesolowski VDF `y = x^{2^T} mod N`: if the verifier does not reject
small-order elements `x in {-1, 0, 1} mod N`, a cheating prover can submit
`x = N - 1` (`-1 mod N`) and output `y = 1 mod N`, `pi = 1` in `O(1)` time
without performing `T` sequential squarings. Rejecting `x % N in (0, 1, N - 1)`
blocks the shortcut 100%.

Primitive : vdf wesolowski small order
Technique : C946: Wesolowski VDF Small-Order Element Shortcut Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c946_vdf_wesolowski_small_order.py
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
N = 1009 * 1013


def verify_vdf_vuln(x: int, y: int, t_steps: int) -> bool:
    return pow(x, pow(2, t_steps), N) == y % N


def verify_vdf_strict(x: int, y: int, t_steps: int) -> bool:
    if x % N in (0, 1, N - 1):
        return False
    return pow(x, pow(2, t_steps), N) == y % N


def main() -> dict[str, int]:
    rng = seeded_rng(10946)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        t_steps = rng.randint(10, 30)
        x_small = N - 1
        if verify_vdf_vuln(x_small, 1, t_steps):
            recovered += 1
        if verify_vdf_strict(x_small, 1, t_steps):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C946 Wesolowski VDF Small Order: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
