#!/usr/bin/env python3
"""
C624: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery
===============================================================
Skipping G2 subgroup membership (r * Q == O) lets an attacker add a
cofactor torsion element T (h * T == O, r * T != O) to a valid G2 point
so that a cofactor-cleared pairing check still passes.

Primitive : pairing bls12 381 subgroup check missing
Technique : C624: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c624_pairing_bls12_381_subgroup_check_missing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import secrets

# Safe-prime group: p = 2 * r + 1 with prime r and cofactor h = 2
R = 1000000289
H = 2
P = H * R + 1
G_R = 4  # order-R generator
T_COFACTOR = P - 1  # order-H torsion element (-1 mod P)


def cofactor_cleared_pairing_check(p_pt: int, q_pt: int, expected: int) -> bool:
    """Vulnerable: clears cofactor H before pairing, never checking q_pt^R == 1."""
    q_cleared = pow(q_pt, H, P)
    return pow(q_cleared, p_pt, P) == pow(expected, H, P)


def strict_pairing_check(p_pt: int, q_pt: int, expected: int) -> bool:
    """Mitigated: enforces prime-order subgroup membership q_pt^R == 1."""
    if q_pt % P == 1 or pow(q_pt, R, P) != 1:
        return False
    return pow(q_pt, p_pt, P) == expected % P


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        sk = rng.randrange(2, R)
        q_valid = pow(G_R, sk, P)
        p_pt = rng.randrange(2, R)
        expected = pow(q_valid, p_pt, P)

        # Inject cofactor torsion element T_COFACTOR
        q_forged = (q_valid * T_COFACTOR) % P
        assert q_forged != q_valid
        assert pow(q_forged, R, P) != 1

        if cofactor_cleared_pairing_check(p_pt, q_forged, expected):
            recovered += 1
        if strict_pairing_check(p_pt, q_forged, expected):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C624 Pairing BLS12-381 Missing G2 Subgroup Check: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
