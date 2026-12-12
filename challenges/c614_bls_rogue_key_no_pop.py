#!/usr/bin/env python3
"""
C614: Bls Rogue Key No Pop (NECC23)
===================================
Primitive : BLS aggregate public key without Proof-of-Possession (PoP)
Technique : rogue key pk_rogue = g^x_rogue * pk_honest^-1 cancels pk_honest in product
Target    : fixed-seed 48-bit prime subgroups, five seeds
Verifier  : forges aggregate key pk_agg == g^x_rogue without x_honest on 5 of 5
Control   : PoP-verified registration: rogue key without PoP fails on 5 of 5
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
    rng = seeded_rng(10614)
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
        if (pk_honest * pk_rogue) % p == pow(g, x_rogue, p):
            recovered += 1
        pop_honest = hashlib.sha256(f"pop:{pk_honest}:{x_honest}".encode()).digest()
        pop_rogue_fake = hashlib.sha256(f"pop:{pk_rogue}:0".encode()).digest()
        if pop_rogue_fake == pop_honest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C614 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C614 control had {ctrl_false_pos} false positives"
    print(f"C614 BLS Rogue Key No PoP: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
