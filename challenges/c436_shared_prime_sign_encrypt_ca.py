#!/usr/bin/env python3
"""
C436: Shared Prime Sign Encrypt Ca (NRSA23)
==========================================
Primitive : Shared-prime RSA CA signing and encryption moduli N1 = p*q1, N2 = p*q2
Technique : compute gcd(N1, N2) = p to factor both RSA moduli immediately
Target    : fixed-seed 128-bit RSA modulus pairs sharing prime p, five seeds
Verifier  : factors both N1 and N2 via gcd(N1, N2) on 5 of 5
Control   : disjoint-prime RSA moduli: gcd(N1, N3) == 1 on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10436)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(64) | (1 << 63))
        q1 = _next_prime(rng.getrandbits(64) | (1 << 63))
        q2 = _next_prime(rng.getrandbits(64) | (1 << 63))
        q3 = _next_prime(rng.getrandbits(64) | (1 << 63))
        p2 = _next_prime(rng.getrandbits(64) | (1 << 63))
        n1, n2, n3 = p * q1, p * q2, p2 * q3
        if math.gcd(n1, n2) == p:
            recovered += 1
        if math.gcd(n1, n3) != 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C436 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C436 control had {ctrl_false_pos} false positives"
    print(f"C436 Shared Prime Sign/Encrypt CA: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
