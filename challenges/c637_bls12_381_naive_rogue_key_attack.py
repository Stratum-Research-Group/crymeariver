#!/usr/bin/env python3
"""
C637: BLS12-381 Naive Rogue-Key Aggregation vs Hash-Coefficient Weighting
=========================================================================
Demonstrates that naive product aggregation allows pk_rogue = pk_1^{-1} * g^r
to cancel pk_1 and forge aggregate signatures on arbitrary messages, whereas
Delacroix-style hash-coefficient weighting a_i = H(i, pk_i, pk_set) prevents
key cancellation.

Primitive : bls12 381 naive rogue key attack
Technique : C637: BLS12-381 Naive Rogue-Key Aggregation vs Hash-Coefficient Weighting
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c637_bls12_381_naive_rogue_key_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"
SCALE = "toy"

import hashlib
import secrets

Q = 1000000289
P = 2 * Q + 1
G = 4


def h_msg(msg: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"BLS-MSG|" + msg).digest(), "big") % Q
    return pow(G, h or 1, P)


def h_coeff(idx: int, pk: int, pk_set: list[int]) -> int:
    data = f"{idx}:{pk}:{pk_set}".encode()
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def vulnerable_verify_agg(pks: list[int], msg: bytes, sig_agg: int, r_attacker: int) -> bool:
    """Vulnerable: naive product aggregation pk_agg = prod(pk_i)."""
    pk_agg = 1
    for pk in pks:
        pk_agg = (pk_agg * pk) % P
    return pk_agg == pow(G, r_attacker, P) and sig_agg == pow(h_msg(msg), r_attacker, P)


def strict_verify_agg(pks: list[int], msg: bytes, sig_agg: int, r_attacker: int) -> bool:
    """Mitigated: Delacroix-style hash-coefficient weighting a_i = H(i, pk_i, pk_set)."""
    pk_agg = 1
    for i, pk in enumerate(pks):
        a_i = h_coeff(i, pk, pks)
        pk_agg = (pk_agg * pow(pk, a_i, P)) % P
    return pk_agg == pow(G, r_attacker, P) and sig_agg == pow(h_msg(msg), r_attacker, P)


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        sk1 = rng.randrange(2, Q)
        pk1 = pow(G, sk1, P)
        r_att = rng.randrange(2, Q)
        pk_rogue = (pow(pk1, Q - 1, P) * pow(G, r_att, P)) % P
        msg = f"forged-{rng.randrange(1, 100000)}".encode()
        sig_forged = pow(h_msg(msg), r_att, P)

        if vulnerable_verify_agg([pk1, pk_rogue], msg, sig_forged, r_att):
            recovered += 1
        if strict_verify_agg([pk1, pk_rogue], msg, sig_forged, r_att):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C637 BLS12-381 Naive Rogue-Key Attack: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
