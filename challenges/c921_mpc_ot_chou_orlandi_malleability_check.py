#!/usr/bin/env python3
"""
C921: MPC OT Chou-Orlandi Missing Subgroup Check
================================================
In Chou-Orlandi OT over a safe-prime group P = 2*Q + 1, if the sender
skips checking B^Q == 1 (mod P), a malicious receiver can send B = -1
(order 2) to leak sk mod 2.
Control: enforcing B^Q == 1 (mod P) and B != 1 rejects torsion points (0/5).

Primitive : mpc ot chou orlandi malleability check
Technique : C921: MPC OT Chou-Orlandi Missing Subgroup Check
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c921_mpc_ot_chou_orlandi_malleability_check.py
Control   : enforcing B^Q == 1 (mod P) and B != 1 rejects torsion points (0/5).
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
P = 2 * Q + 1


def main() -> dict[str, int]:
    seeds = (10903, 10921)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a_sender = rng.randrange(2, Q)
            b_torsion = P - 1
            leaked_lsb = 0 if pow(b_torsion, a_sender, P) == 1 else 1
            if leaked_lsb == (a_sender & 1):
                recovered += 1

            if pow(b_torsion, Q, P) == 1:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C921 MPC OT Chou-Orlandi Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
