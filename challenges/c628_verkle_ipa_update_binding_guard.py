#!/usr/bin/env python3
"""
C628: Verkle-Tree IPA Commitment-Update Binding Guard
====================================================
In a Verkle tree using Pedersen/IPA vector commitments C = prod_i G_i^{v_i},
updating leaf i by delta_v must update the node commitment by G_i^{delta_v}.
If a verifier checks against the wrong basis G_0 or skips the homomorphic
update equation, an attacker can forge arbitrary leaf-update transitions.

Primitive : verkle ipa update binding guard
Technique : C628: Verkle-Tree IPA Commitment-Update Binding Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c628_verkle_ipa_update_binding_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"
SCALE = "toy"

import secrets

Q = 1000000289
P = 2 * Q + 1
BASES = [pow(4, i + 1, P) for i in range(4)]


def commit_vector(vals: list[int]) -> int:
    acc = 1
    for g_i, v_i in zip(BASES, vals):
        acc = (acc * pow(g_i, v_i % Q, P)) % P
    return acc


def vulnerable_verify_update(c_old: int, c_new: int, idx: int, delta_v: int) -> bool:
    """Vulnerable: checks group membership only, ignoring basis G_idx^{delta_v}."""
    _ = (c_old, idx, delta_v)
    return 1 < c_new < P and pow(c_new, Q, P) == 1


def strict_verify_update(c_old: int, c_new: int, idx: int, delta_v: int) -> bool:
    """Mitigated: enforces C_new == C_old * G_idx^{delta_v} (mod P)."""
    if not (0 <= idx < len(BASES)):
        return False
    expected = (c_old * pow(BASES[idx], delta_v % Q, P)) % P
    return c_new % P == expected


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        vals = [rng.randrange(1, Q) for _ in range(4)]
        c_old = commit_vector(vals)
        idx = rng.randrange(0, 4)
        delta_v = rng.randrange(1, 1000)

        # Attacker supplies a valid group element that does not match delta_v at idx
        forged_vals = list(vals)
        forged_vals[idx] = (forged_vals[idx] + delta_v + 1) % Q
        c_forged = commit_vector(forged_vals)

        if vulnerable_verify_update(c_old, c_forged, idx, delta_v):
            recovered += 1
        if strict_verify_update(c_old, c_forged, idx, delta_v):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C628 Verkle-Tree IPA Commitment-Update Guard: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
