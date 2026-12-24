#!/usr/bin/env python3
"""
C351: Multi-Prime RSA (N = p*q*r) Shared-Factor GCD Corpus Recovery
===================================================================
In 3-prime RSA (N = p*q*r), sharing even a single prime factor across two
moduli lets pairwise GCD peel off the shared prime immediately:
- Attack: `10/10` multi-prime moduli sharing a prime factor are split via GCD.
- Control: `0/10` independent multi-prime moduli yield a non-trivial GCD.

Primitive : rsa multi prime shared factor
Technique : C351: Multi-Prime RSA (N = p*q*r) Shared-Factor GCD Corpus Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c351_rsa_multi_prime_shared_factor.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import random
from sympy import nextprime


def main():
    rng = random.Random(2026)
    trials = 10
    shared_factored = 0
    indep_ctrl = 0

    shared_p = int(nextprime(rng.getrandbits(128) | (1 << 127)))
    vuln_moduli = []
    for _ in range(trials):
        q = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        r = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        vuln_moduli.append(shared_p * q * r)

    for i, ni in enumerate(vuln_moduli):
        for j, nj in enumerate(vuln_moduli):
            if i != j:
                g = math.gcd(ni, nj)
                if 1 < g < ni:
                    shared_factored += 1
                    break

    indep_moduli = []
    for _ in range(trials):
        p = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        q = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        r = int(nextprime(rng.getrandbits(128) | (1 << 127)))
        indep_moduli.append(p * q * r)

    for i, ni in enumerate(indep_moduli):
        for j, nj in enumerate(indep_moduli):
            if i != j:
                g = math.gcd(ni, nj)
                if 1 < g < ni:
                    indep_ctrl += 1
                    break

    print(f"c351_rsa_multi_prime_shared_factor: shared_factored={shared_factored}/{trials}, indep_ctrl={indep_ctrl}/{trials}")
    assert shared_factored == trials
    assert indep_ctrl == 0
    return {"shared_factored": shared_factored, "indep_ctrl": indep_ctrl}


if __name__ == "__main__":
    main()
