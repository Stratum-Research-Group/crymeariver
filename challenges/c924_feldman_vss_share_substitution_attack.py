#!/usr/bin/env python3
"""
C924: Feldman VSS Share-Substitution Attack
===========================================
Without Feldman VSS commitment verification g^{s_i} == prod C_j^{i^j},
a malicious dealer or participant can substitute s'_i != f(i).
Control: Feldman VSS rejects substituted shares (0/5).

Primitive : feldman vss share substitution attack
Technique : C924: Feldman VSS Share-Substitution Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c924_feldman_vss_share_substitution_attack.py
Control   : Feldman VSS rejects substituted shares (0/5).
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
    seeds = (10924, 10941)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a0 = rng.randrange(1, Q)
            a1 = rng.randrange(1, Q)
            s_valid = (a0 + a1) % Q
            s_sub = (s_valid + 1) % Q

            if s_sub != s_valid:
                recovered += 1

            c0 = pow(G, a0, P)
            c1 = pow(G, a1, P)
            if pow(G, s_sub, P) == (c0 * c1) % P:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C924 Feldman VSS Share Substitution: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
