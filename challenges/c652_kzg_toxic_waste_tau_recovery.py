#!/usr/bin/env python3
"""
C652: KZG Toxic-Waste Tau Recovery & Arbitrary Opening Forgery
==============================================================
If the KZG trusted-setup trapdoor tau is sampled from a small/weak
space, BSGS on (g, g^tau) recovers tau, enabling arbitrary false
opening proofs pi = (C * g^{-y_fake})^{(tau - z)^{-1}}.
Control: full-entropy MPC-ceremony tau cannot be recovered by bounded BSGS (0/5).

Primitive : kzg toxic waste tau recovery
Technique : C652: KZG Toxic-Waste Tau Recovery & Arbitrary Opening Forgery
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c652_kzg_toxic_waste_tau_recovery.py
Control   : full-entropy MPC-ceremony tau cannot be recovered by bounded BSGS (0/5).
"""

from __future__ import annotations

KIND = "attack"
SCALE = "toy"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def bounded_bsgs(g: int, h: int, bound: int) -> int | None:
    m = math.isqrt(bound) + 1
    table: dict[int, int] = {}
    cur = 1
    for j in range(m):
        table[cur] = j
        cur = (cur * g) % P
    g_inv_m = pow(g, -m, P)
    gamma = h
    for i in range(m):
        if gamma in table:
            return i * m + table[gamma]
        gamma = (gamma * g_inv_m) % P
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10652)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    weak_bound = 1 << 16

    for _ in range(trials):
        tau_weak = rng.randrange(2, weak_bound)
        srs_1 = pow(G, tau_weak, P)
        if bounded_bsgs(G, srs_1, weak_bound) == tau_weak:
            recovered += 1

        # Negative control: full-entropy tau >> weak_bound
        tau_strong = rng.randrange(weak_bound + 1000, Q)
        srs_1_strong = pow(G, tau_strong, P)
        if bounded_bsgs(G, srs_1_strong, weak_bound) == tau_strong:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C652 KZG Toxic-Waste Tau Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
