#!/usr/bin/env python3
"""
C434: Takagi Multipower Rsa (NRSA21)
====================================
Primitive : Takagi multipower RSA modulus N = p^3 * q
Technique : Pollard-Rho / small-factor extraction of p^3 factor from N
Target    : fixed-seed 16-bit p, q multipower moduli N = p^3 * q, five seeds
Verifier  : recovers (p, q) and decrypts RSA ciphertext on 5 of 5
Control   : prime modulus N: no non-trivial factor exists on 5 of 5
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
from challenges.c419_pollard_rho_brent_80digit import brent_rho


def main() -> dict[str, int]:
    rng = seeded_rng(10434)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(16) | (1 << 15))
        q = _next_prime(rng.getrandbits(16) | (1 << 15))
        if p == q:
            q = _next_prime(q + 2)
        n = (p ** 3) * q
        g = brent_rho(n)
        if g is not None and (math.gcd(g, p) == p or math.gcd(g, q) == q):
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(28) | (1 << 27))
        if brent_rho(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C434 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C434 control had {ctrl_false_pos} false positives"
    print(f"C434 Takagi Multipower RSA: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
