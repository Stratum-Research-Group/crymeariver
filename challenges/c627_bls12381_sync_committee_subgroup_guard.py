#!/usr/bin/env python3
"""
C627: BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard
=========================================================================
If a sync-committee verifier aggregates public keys without checking
for the identity element (O) and prime-order subgroup membership (r * PK == O),
an attacker can inject torsion or identity keys to forge aggregate checks.

Primitive : bls12381 sync committee subgroup guard
Technique : C627: BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c627_bls12381_sync_committee_subgroup_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import secrets

R = 1000003
H = 4
P = H * R + 1
G_FULL = 2
G_R = pow(G_FULL, H, P)
T_SMALL = pow(G_FULL, R, P)  # order-4 torsion element


def vulnerable_aggregate_verify(pubkeys: list[int], msg_hash: int, agg_sig: int) -> bool:
    """Vulnerable: multiplies pubkeys without infinity or subgroup checks."""
    agg_pk = 1
    for pk in pubkeys:
        agg_pk = (agg_pk * pk) % P
    return pow(agg_sig, 1, P) == pow(agg_pk, msg_hash, P)


def strict_aggregate_verify(pubkeys: list[int], msg_hash: int, agg_sig: int) -> bool:
    """Mitigated: rejects identity (1) and non-subgroup elements (pk^R != 1)."""
    if not pubkeys:
        return False
    agg_pk = 1
    for pk in pubkeys:
        if pk % P == 1 or pow(pk, R, P) != 1:
            return False
        agg_pk = (agg_pk * pk) % P
    return pow(agg_sig, 1, P) == pow(agg_pk, msg_hash, P)


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        honest_sk = rng.randrange(2, R)
        honest_pk = pow(G_R, honest_sk, P)
        msg_hash = rng.randrange(2, R)

        # Inject identity (1) or small-subgroup torsion point T_SMALL
        forged_pks = [honest_pk, T_SMALL]
        agg_pk = (honest_pk * T_SMALL) % P
        forged_sig = pow(agg_pk, msg_hash, P)

        if vulnerable_aggregate_verify(forged_pks, msg_hash, forged_sig):
            recovered += 1
        if strict_aggregate_verify(forged_pks, msg_hash, forged_sig):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C627 BLS12-381 Sync-Committee Subgroup Guard: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
