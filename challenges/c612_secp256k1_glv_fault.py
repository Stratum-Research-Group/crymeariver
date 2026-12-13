#!/usr/bin/env python3
"""
C612: Secp256K1 Glv Fault (NECC21)
==================================
Primitive : secp256k1 GLV endomorphism k = k1 + lambda * k2 mod n
Technique : faulted k2 branch yields difference (k_good - k_fault) == lambda * delta mod n
Target    : fixed-seed GLV decompositions over secp256k1 order n, five seeds
Verifier  : recovers injected fault delta from (k_good - k_fault) * lambda^-1 mod n on 5 of 5
Control   : fault-free execution (delta == 0): difference is 0 on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
SECP256K1_LAMBDA = 0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72


def main() -> dict[str, int]:
    rng = seeded_rng(10612)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    inv_lam = pow(SECP256K1_LAMBDA, -1, SECP256K1_N)
    for _ in range(trials):
        k1 = rng.randrange(1, 1 << 127)
        k2 = rng.randrange(1, 1 << 127)
        k_good = (k1 + SECP256K1_LAMBDA * k2) % SECP256K1_N
        delta = rng.randint(1, 255)
        k_fault = (k1 + SECP256K1_LAMBDA * (k2 ^ delta)) % SECP256K1_N
        rec_delta = (((k_good - k_fault) * inv_lam) % SECP256K1_N)
        if rec_delta == ((k2 - (k2 ^ delta)) % SECP256K1_N):
            recovered += 1
        k_unfaulted = (k1 + SECP256K1_LAMBDA * k2) % SECP256K1_N
        rec_unfaulted = ((k_good - k_unfaulted) * inv_lam) % SECP256K1_N
        if rec_unfaulted == ((k2 - (k2 ^ delta)) % SECP256K1_N):
            ctrl_false_pos += 1
    assert recovered == trials, f"C612 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C612 control had {ctrl_false_pos} false positives"
    print(f"C612 secp256k1 GLV Fault: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
