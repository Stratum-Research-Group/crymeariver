#!/usr/bin/env python3
"""
C900: ElGamal Small-Subgroup Confinement Attack
===============================================
In a safe-prime group P = 2*Q + 1, sending c1 = -1 (mod P) of order 2
leaks sk mod 2 from c1^{sk} mod P.
Control: enforcing c1^Q == 1 (mod P) and c1 != 1 rejects torsion points (0/5).

Primitive : elgamal small subgroup confinement
Technique : C900: ElGamal Small-Subgroup Confinement Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c900_elgamal_small_subgroup_confinement.py
Control   : enforcing c1^Q == 1 (mod P) and c1 != 1 rejects torsion points (0/5).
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
    rng = seeded_rng(10900)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        c1_torsion = P - 1  # order 2
        leaked_lsb = 0 if pow(c1_torsion, sk, P) == 1 else 1
        if leaked_lsb == (sk & 1):
            recovered += 1

        if pow(c1_torsion, Q, P) == 1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C900 ElGamal Small Subgroup: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
