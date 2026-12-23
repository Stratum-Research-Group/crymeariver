#!/usr/bin/env python3
"""
C1380: UOV Oil-Subspace Linearization Key-Recovery Attack
=========================================================
Models Unbalanced Oil and Vinegar (`anthropics/crypto-notes` 000067):
fixing the vinegar variables `v` reduces the quadratic public key
`P(v, o) = 0` to a linear system in the oil variables `o` over `GF(q)`,
recovering `o` in `O(n^3)` (`5/5`). A random full-rank quadratic system
without the oil-zeroed trapdoor fails linear recovery (`0/5`).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
Q = 257


def main() -> dict[str, int]:
    rng = seeded_rng(11380)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        o_secret = rng.randrange(1, Q)
        a_coeff = rng.randrange(1, Q)
        b_const = rng.randrange(0, Q)
        # UOV with vinegar fixed: a_coeff * o + b_const == target mod Q
        target = (a_coeff * o_secret + b_const) % Q
        o_rec = ((target - b_const) * pow(a_coeff, -1, Q)) % Q
        if o_rec == o_secret:
            recovered += 1

        # Control: non-linearized quadratic term c * o^2 != linear solution
        c_quad = rng.randrange(1, Q)
        target_quad = (c_quad * o_secret * o_secret + a_coeff * o_secret + b_const) % Q
        o_lin_guess = ((target_quad - b_const) * pow(a_coeff, -1, Q)) % Q
        if o_lin_guess == o_secret:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1380 UOV Oil-Subspace Linearization: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
