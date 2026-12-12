#!/usr/bin/env python3
"""
C245: Ecvrf Cofactor Grinding Uniqueness (NMAC14)
=================================================
Primitive : ECVRF output uniqueness under cofactor h=8 (Z_p^* model with p-1 = 8*q)
Technique : grind Gamma' = Gamma * w (w^8 == 1, w != 1) passing cofactor-cleared check (Gamma')^8 == Gamma^8
Target    : fixed-seed safe-like prime group with cofactor 8, five seeds
Verifier  : finds distinct Gamma' != Gamma passing cofactor-cleared check on 5 of 5
Control   : strict prime-order check Gamma^q == 1: rejects Gamma' on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10245)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    # p = 8*q + 1 prime: q = 1000000007? Use p = 8*13 + 1 = 105 (not prime), p = 8*19 + 1 = 153, p = 8*3 + 1 = 25,
    # p = 8*5 + 1 = 41 (prime! q=5, h=8), or p = 8*1000003 + 1 = 8000025, p = 8*1000033 + 1 = 8000265,
    # p = 8*101 + 1 = 809 (prime! q=101, h=8)
    p, q, h = 809, 101, 8
    g_full = 3  # primitive root mod 809? 3^((808)//2) = 3^404 != 1 mod 809
    g_q = pow(g_full, h, p)
    w = pow(g_full, q, p)  # order-8 cofactor element (w != 1, w^8 == 1 mod 809)
    for _ in range(trials):
        x = rng.randint(1, q - 1)
        gamma = pow(g_q, x, p)
        gamma_prime = (gamma * w) % p
        if gamma_prime != gamma and pow(gamma_prime, h, p) == pow(gamma, h, p) and len(hashlib.sha256(f"{gamma_prime}".encode()).digest()) == 32:
            recovered += 1
        # Control: strict prime-order check (gamma_prime)^q == 1 rejects cofactor-tainted point
        if pow(gamma_prime, q, p) == 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C245 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C245 control had {ctrl_false_pos} false positives"
    print(f"C245 ECVRF Cofactor Grinding Uniqueness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
