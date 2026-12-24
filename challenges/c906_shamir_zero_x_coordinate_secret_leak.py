#!/usr/bin/env python3
"""
C906: Shamir Zero x-Coordinate (x_i == 0) Secret Leak
=====================================================
Evaluating Shamir polynomial f(x) at x_i = 0 directly outputs f(0) = secret.
Control: enforcing x_i >= 1 (x_i != 0 mod Q) prevents direct secret leak (0/5).

Primitive : shamir zero x coordinate secret leak
Technique : C906: Shamir Zero x-Coordinate (x_i == 0) Secret Leak
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c906_shamir_zero_x_coordinate_secret_leak.py
Control   : enforcing x_i >= 1 (x_i != 0 mod Q) prevents direct secret leak (0/5).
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
    rng = seeded_rng(10906)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        # x_i = 0 leaks secret directly
        if (secret + a1 * 0) % Q == secret:
            recovered += 1
        # x_i = 1 hides secret behind a1
        if (secret + a1 * 1) % Q == secret:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C906 Shamir Zero x Secret Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
