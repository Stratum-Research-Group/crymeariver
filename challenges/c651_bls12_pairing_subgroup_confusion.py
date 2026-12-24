#!/usr/bin/env python3
"""
C651: BLS12-381 Pairing Subgroup Confusion Attack
=================================================
If a pairing verifier clears the cofactor h before checking e(P, Q)
without enforcing prime-order subgroup membership Q^r == 1, an attacker
can inject a torsion component T (T^h == 1, T^r != 1) into Q.
Control: strict subgroup check Q^r == 1 rejects torsion-injected Q (0/5).

Primitive : bls12 pairing subgroup confusion
Technique : C651: BLS12-381 Pairing Subgroup Confusion Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c651_bls12_pairing_subgroup_confusion.py
Control   : strict subgroup check Q^r == 1 rejects torsion-injected Q (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

R = 1000000289
H = 2
P = H * R + 1
G_R = 4
T_COFACTOR = P - 1


def vuln_pairing_check(p_pt: int, q_pt: int, expected: int) -> bool:
    return pow(pow(q_pt, H, P), p_pt, P) == pow(expected, H, P)


def strict_pairing_check(p_pt: int, q_pt: int, expected: int) -> bool:
    if q_pt % P == 1 or pow(q_pt, R, P) != 1:
        return False
    return pow(q_pt, p_pt, P) == expected % P


def main() -> dict[str, int]:
    rng = seeded_rng(10651)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, R)
        q_valid = pow(G_R, sk, P)
        p_pt = rng.randrange(2, R)
        expected = pow(q_valid, p_pt, P)
        q_forged = (q_valid * T_COFACTOR) % P

        if vuln_pairing_check(p_pt, q_forged, expected):
            recovered += 1
        if strict_pairing_check(p_pt, q_forged, expected):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C651 BLS12-381 Pairing Subgroup Confusion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
