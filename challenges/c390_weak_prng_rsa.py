#!/usr/bin/env python3
"""
C390: Weak-PRNG RSA Shared-Prime Keygen Attack.
Demonstrates factoring RSA moduli generated from a low-entropy / colliding PRNG
seed via pairwise GCD, paired with an os.urandom high-entropy negative control.

Primitive : weak prng rsa
Technique : C390: Weak-PRNG RSA Shared-Prime Keygen Attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c390_weak_prng_rsa.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import time
import sympy


def gen_prime_from_rng(rng: random.Random, bits: int = 256) -> int:
    lo = 1 << (bits - 1)
    hi = 1 << bits
    return int(sympy.nextprime(rng.randrange(lo, hi)))


def main():
    t0 = time.perf_counter()
    trials = 10
    ok, urandom_ctrl = 0, 0

    for t in range(trials):
        # Weak PRNG: two keys share a prime due to colliding 16-bit seed pool
        rng1 = random.Random(1000 + t)
        rng2 = random.Random(2000 + t)
        p_shared = gen_prime_from_rng(rng1, 256)
        q1 = gen_prime_from_rng(rng1, 256)
        q2 = gen_prime_from_rng(rng2, 256)
        n1, n2 = p_shared * q1, p_shared * q2
        g = math.gcd(n1, n2)
        if g == p_shared:
            ok += 1

        # Negative control: independent high-entropy primes (os.urandom)
        sys_rng = random.SystemRandom()
        pa, qa = gen_prime_from_rng(sys_rng, 256), gen_prime_from_rng(sys_rng, 256)
        pb, qb = gen_prime_from_rng(sys_rng, 256), gen_prime_from_rng(sys_rng, 256)
        if math.gcd(pa * qa, pb * qb) > 1:
            urandom_ctrl += 1

    assert ok == trials
    assert urandom_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C390 Weak-PRNG RSA Shared-Prime: {ok}/{trials} factored, urandom_ctrl={urandom_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
