#!/usr/bin/env python3
"""
C892: Shamir Tompa-Woll Cheating Attack
=======================================
In plain Shamir secret sharing without VSS, a cheating participant
can submit s'_1 = s_1 + delta * lambda_1^{-1} to shift the reconstructed
secret to S + delta while recovering S themselves.
Control: Feldman VSS rejects the perturbed share s'_1 != s_1 (0/5).

Primitive : shamir tompa woll cheating
Technique : C892: Shamir Tompa-Woll Cheating Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c892_shamir_tompa_woll_cheating.py
Control   : Feldman VSS rejects the perturbed share s'_1 != s_1 (0/5).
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
    seeds = (10892, 10901)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            a0 = rng.randrange(1, Q)
            a1 = rng.randrange(1, Q)
            s1 = (a0 + a1 * 1) % Q
            s2 = (a0 + a1 * 2) % Q
            delta = rng.randrange(1, 1000)
            # lambda_1 = 2, lambda_2 = -1; shift s1 by delta * 2^{-1}
            s1_cheated = (s1 + delta * pow(2, -1, Q)) % Q
            if (2 * s1_cheated - s2) % Q == (a0 + delta) % Q:
                recovered += 1

            # Feldman VSS rejects s1_cheated
            c0 = pow(G, a0, P)
            c1 = pow(G, a1, P)
            if pow(G, s1_cheated, P) == (c0 * c1) % P:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C892 Shamir Tompa-Woll Cheating: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
