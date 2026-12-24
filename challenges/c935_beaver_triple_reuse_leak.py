#!/usr/bin/env python3
"""
C935: MPC Beaver Triple Reuse Plaintext-Difference Leak
=======================================================
Models SPDZ/Beaver-triple multiplication: opening `d = x - a mod Q` for
two multiplications `(x1, y1)` and `(x2, y2)` that reuse the same Beaver
triple `(a, b, c)` leaks `d1 - d2 = x1 - x2 mod Q` directly to every party.
Using a fresh Beaver triple `(a2, b2, c2)` per multiplication blocks the leak.

Primitive : beaver triple reuse leak
Technique : C935: MPC Beaver Triple Reuse Plaintext-Difference Leak
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c935_beaver_triple_reuse_leak.py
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
SCALE = "toy"
Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10935)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x1 = rng.randrange(1, Q)
        x2 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        a2 = rng.randrange(1, Q)
        while a2 == a1:
            a2 = rng.randrange(1, Q)

        # Reused Beaver triple: d1 = x1 - a1, d2 = x2 - a1
        d1 = (x1 - a1) % Q
        d2_reused = (x2 - a1) % Q
        if (d1 - d2_reused) % Q == (x1 - x2) % Q:
            recovered += 1

        # Fresh Beaver triple: d2_fresh = x2 - a2
        d2_fresh = (x2 - a2) % Q
        if (d1 - d2_fresh) % Q == (x1 - x2) % Q:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C935 Beaver Triple Reuse Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
