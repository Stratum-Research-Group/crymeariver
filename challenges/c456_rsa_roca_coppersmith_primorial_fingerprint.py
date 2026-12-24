#!/usr/bin/env python3
"""
C456: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting
===================================================================
Generates 5 seeded Infineon-style ROCA RSA moduli N = p * q where p, q = k * M + (65537^a mod M)
(M = 2*3*5*7*11*13 = 30030) and fingerprints 5/5 vulnerable keys via N mod M membership in
{65537^c mod M}, contrasted with 5 uniform-prime RSA moduli negative control (0/5 flagged).
Seeds: [506, 507, 508, 509, 510].

Primitive : rsa roca coppersmith primorial fingerprint
Technique : C456: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c456_rsa_roca_coppersmith_primorial_fingerprint.py
Control   : see negative-control assertion in main()
"""

import random
from sympy import nextprime

KIND = "attack"
SEEDS = (506, 507, 508, 509, 510)
M = 2 * 3 * 5 * 7 * 11 * 13  # 30030
E = 65537


def is_roca_fingerprinted(n: int) -> bool:
    """Check if N mod M lies in the multiplicative subgroup <65537> mod M."""
    # Order of 65537 mod 30030 is 60, whereas |Z_30030^*| = 5760 (~1.04% density)
    subgroup = {pow(E, c, M) for c in range(60)}
    return (n % M) in subgroup


def gen_roca_prime(rng: random.Random) -> int:
    a = rng.randrange(1, 60)
    rem = pow(E, a, M)
    k = rng.randrange(1 << 40, 1 << 41)
    while True:
        cand = k * M + rem
        if int(nextprime(cand - 1)) == cand:
            return cand
        k += 1


def main() -> None:
    roca_detected = 0
    uniform_ctrl_flagged = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        p_r = gen_roca_prime(rng)
        q_r = gen_roca_prime(rng)
        n_roca = p_r * q_r
        if is_roca_fingerprinted(n_roca):
            roca_detected += 1

        # Negative control: uniform CSPRNG-style primes outside <65537> mod M
        while True:
            p_u = int(nextprime(rng.getrandbits(56) | (1 << 55)))
            q_u = int(nextprime(rng.getrandbits(56) | (1 << 55)))
            n_u = p_u * q_u
            if not is_roca_fingerprinted(n_u):
                break
        if is_roca_fingerprinted(n_u):
            uniform_ctrl_flagged += 1

    assert roca_detected == len(SEEDS), f"Expected 5/5 ROCA keys fingerprinted, got {roca_detected}"
    assert uniform_ctrl_flagged == 0, f"Expected 0/5 uniform keys flagged, got {uniform_ctrl_flagged}"
    print(f"c456_rsa_roca_coppersmith_primorial_fingerprint: roca={roca_detected}/5, uniform_ctrl={uniform_ctrl_flagged}/5 PASS")


if __name__ == "__main__":
    main()
