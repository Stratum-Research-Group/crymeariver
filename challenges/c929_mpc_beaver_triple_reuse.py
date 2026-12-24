#!/usr/bin/env python3
"""
C929: MPC Beaver Triple Reuse Secret-Input Leak
===============================================
Reusing the same Beaver triple (a, b, c) across two multiplications
reveals d1 - d2 = x1 - x2 (mod Q), leaking private inputs.
Control: fresh Beaver triple (a2 != a1) hides x1 - x2 (0/5).

Primitive : mpc beaver triple reuse
Technique : C929: MPC Beaver Triple Reuse Secret-Input Leak
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c929_mpc_beaver_triple_reuse.py
Control   : fresh Beaver triple (a2 != a1) hides x1 - x2 (0/5).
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
    seeds = (10883, 10929)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            x1 = rng.randrange(1, Q)
            x2 = rng.randrange(1, Q)
            a1 = rng.randrange(1, Q)
            d1 = (x1 - a1) % Q
            d2_reused = (x2 - a1) % Q
            if (d1 - d2_reused) % Q == (x1 - x2) % Q:
                recovered += 1

            a2 = rng.randrange(1, Q)
            while a2 == a1:
                a2 = rng.randrange(1, Q)
            d2_fresh = (x2 - a2) % Q
            if (d1 - d2_fresh) % Q == (x1 - x2) % Q:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C929 MPC Beaver Triple Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
