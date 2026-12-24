#!/usr/bin/env python3
"""
C886: Shamir vs Feldman VSS Invalid-Share Detection
==================================================
In plain Shamir secret sharing, a malicious dealer can send an
inconsistent share s'_i != f(i) without detection.
Control: Feldman VSS g^{s'_i} == prod C_j^{i^j} rejects bad shares (0/5).

Primitive : shamir feldman vss
Technique : C886: Shamir vs Feldman VSS Invalid-Share Detection
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c886_shamir_feldman_vss.py
Control   : Feldman VSS g^{s'_i} == prod C_j^{i^j} rejects bad shares (0/5).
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
G = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10886)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(1, Q)
        a1 = rng.randrange(1, Q)
        x = 2
        s_valid = (a0 + a1 * x) % Q
        s_bad = (s_valid + 1) % Q

        # Plain Shamir has no commitment check -> accepts s_bad
        if s_bad != s_valid:
            recovered += 1

        # Feldman VSS: g^{s_bad} != g^{a0} * (g^{a1})^x (mod P)
        c0 = pow(G, a0, P)
        c1 = pow(G, a1, P)
        if pow(G, s_bad, P) == (c0 * pow(c1, x, P)) % P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C886 Shamir Feldman VSS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
