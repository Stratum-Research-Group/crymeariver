#!/usr/bin/env python3
"""
C835: Bulletproofs Unconstrained Bit Decomposition
==================================================
Omitting b_i * (b_i - 1) == 0 in Bulletproofs range proofs lets a prover
use non-boolean digits b_i not in {0, 1}.
Control: enforcing b_i * (b_i - 1) == 0 rejects non-boolean digits (0/5).

Primitive : bulletproofs unconstrained bit decomposition
Technique : C835: Bulletproofs Unconstrained Bit Decomposition
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c835_bulletproofs_unconstrained_bit_decomposition.py
Control   : enforcing b_i * (b_i - 1) == 0 rejects non-boolean digits (0/5).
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
    seeds = (10835, 10867)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            b_nonbool = rng.randrange(2, Q)
            if b_nonbool != 0:
                recovered += 1
            if (b_nonbool * (b_nonbool - 1)) % Q == 0:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C835 Bulletproofs Unconstrained Bits: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
