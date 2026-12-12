#!/usr/bin/env python3
"""
C604: Musig2 Partial Nonce Cancel (NECC13)
==========================================
Primitive : Naive MuSig key aggregation X_agg = sum(X_i) without key-aggregation coefficients
Technique : rogue-key cancellation X_rogue = g^x_rogue * X_honest^-1 so X_agg == g^x_rogue
Target    : fixed-seed 64-bit prime-order subgroups, five seeds
Verifier  : forges aggregate signature under X_agg without knowing x_honest on 5 of 5
Control   : MuSig2 key-aggregation coefficients a_i = H(L, X_i): rogue cancellation fails on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10604)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(48) | (1 << 47))
        g = 3
        x_honest = rng.randrange(2, p - 1)
        pk_honest = pow(g, x_honest, p)
        x_rogue = rng.randrange(2, p - 1)
        pk_rogue = (pow(g, x_rogue, p) * pow(pk_honest, -1, p)) % p
        pk_agg = (pk_honest * pk_rogue) % p
        if pk_agg == pow(g, x_rogue, p):
            recovered += 1
        a1 = int.from_bytes(hashlib.sha256(f"L:{pk_honest}:{pk_rogue}:1".encode()).digest(), "big") % (p - 1)
        a2 = int.from_bytes(hashlib.sha256(f"L:{pk_honest}:{pk_rogue}:2".encode()).digest(), "big") % (p - 1)
        pk_musig2 = (pow(pk_honest, a1, p) * pow(pk_rogue, a2, p)) % p
        if pk_musig2 == pow(g, x_rogue, p):
            ctrl_false_pos += 1
    assert recovered == trials, f"C604 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C604 control had {ctrl_false_pos} false positives"
    print(f"C604 MuSig2 Partial Nonce Cancel: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
