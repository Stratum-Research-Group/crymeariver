#!/usr/bin/env python3
"""
C885: DKG Proof-of-Possession (PoP) Rogue-Key Attack
====================================================
Without PoP or hash-coefficient weighting, an attacker registers
pk_rogue = pk_1^{-1} * g^r to cancel pk_1 in pk_agg = prod(pk_i).
Control: hash-coefficient weighting a_i = H(i, pk_i, pk_set) blocks it (0/5).

Primitive : dkg pop rogue key
Technique : C885: DKG Proof-of-Possession (PoP) Rogue-Key Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c885_dkg_pop_rogue_key.py
Control   : hash-coefficient weighting a_i = H(i, pk_i, pk_set) blocks it (0/5).
"""

from __future__ import annotations

import hashlib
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
G = 4


def h_coeff(idx: int, pk: int, pk_set: list[int]) -> int:
    data = f"{idx}:{pk}:{pk_set}".encode()
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    seeds = (10885, 10920)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            sk1 = rng.randrange(2, Q)
            pk1 = pow(G, sk1, P)
            r_att = rng.randrange(2, Q)
            pk_rogue = (pow(pk1, Q - 1, P) * pow(G, r_att, P)) % P

            if (pk1 * pk_rogue) % P == pow(G, r_att, P):
                recovered += 1

            pks = [pk1, pk_rogue]
            agg_weighted = (pow(pk1, h_coeff(0, pk1, pks), P) * pow(pk_rogue, h_coeff(1, pk_rogue, pks), P)) % P
            if agg_weighted == pow(G, r_att, P):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C885 DKG PoP Rogue Key: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
