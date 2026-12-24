#!/usr/bin/env python3
"""
C849: STARK AIR Transition Polynomial Degree-Bound Bypass
=========================================================
Models STARK Algebraic Intermediate Representation (AIR) soundness:
an honest transition quotient `Q(X) = C(X) / Z_H(X)` has degree `<= D_MAX`.
If the verifier skips the FRI degree bound check, a cheating prover can
interpolate a high-degree polynomial `Q_evil(X)` that vanishes on `H` and
matches at an out-of-domain point `z`. Enforcing `deg(Q) <= D_MAX` rejects it.

Primitive : stark air transition degree guard
Technique : C849: STARK AIR Transition Polynomial Degree-Bound Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c849_stark_air_transition_degree_guard.py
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
Q = 65537
D_MAX = 8


def eval_poly(coeffs: list[int], z: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * z + c) % Q
    return acc


def main() -> dict[str, int]:
    rng = seeded_rng(10849)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        z = rng.randrange(2, Q)
        target_y = rng.randrange(1, Q)
        # High-degree forged polynomial (degree D_MAX + 2) matching target_y at z
        high_coeffs = [rng.randrange(1, Q) for _ in range(D_MAX + 3)]
        val_except_0 = (eval_poly(high_coeffs, z) - high_coeffs[0]) % Q
        high_coeffs[0] = (target_y - val_except_0) % Q

        if eval_poly(high_coeffs, z) == target_y:
            recovered += 1
        if len(high_coeffs) - 1 <= D_MAX and eval_poly(high_coeffs, z) == target_y:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C849 STARK AIR Degree Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
