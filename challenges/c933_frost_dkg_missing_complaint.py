#!/usr/bin/env python3
"""
C933: FROST DKG Missing Proof-of-Knowledge Rogue-Key Attack
===========================================================
Models FROST (RFC 9591) DKG Round 1: each participant `i` must publish a
Schnorr Proof-of-Knowledge `(R_i, mu_i)` for `C_{i,0} = g^{a_{i,0}}`.
If peers skip PoK verification, a rogue participant can set
`C_{rogue,0} = g^x * C_{victim,0}^{-1}` to cancel the victim's key and
know the aggregate secret `x`. Verifying `g^{mu_i} == R_i * C_{i,0}^c`
rejects forged PoKs 100%.

Primitive : frost dkg missing complaint
Technique : C933: FROST DKG Missing Proof-of-Knowledge Rogue-Key Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c933_frost_dkg_missing_complaint.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SCALE = "toy"
Q = 1000000289
P = 2 * Q + 1
G = 4


def verify_pok(c0: int, r_pok: int, mu: int) -> bool:
    c = int.from_bytes(hashlib.sha256(f"{c0}:{r_pok}".encode()).digest(), "big") % Q
    return pow(G, mu, P) == (r_pok * pow(c0, c, P)) % P


def main() -> dict[str, int]:
    rng = seeded_rng(10933)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_victim = rng.randrange(2, Q - 1)
        c0_victim = pow(G, s_victim, P)
        x_rogue = rng.randrange(2, Q - 1)
        c0_rogue = (pow(G, x_rogue, P) * pow(c0_victim, -1, P)) % P

        # Unguarded: aggregate public key collapses to g^{x_rogue}
        if (c0_victim * c0_rogue) % P == pow(G, x_rogue, P):
            recovered += 1

        # Guarded: rogue cannot produce valid Schnorr PoK without knowing s_rogue = x_rogue - s_victim
        r_fake = pow(G, rng.randrange(2, Q - 1), P)
        mu_fake = rng.randrange(2, Q - 1)
        if verify_pok(c0_rogue, r_fake, mu_fake):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C933 FROST DKG Missing Complaint: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
