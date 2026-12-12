#!/usr/bin/env python3
"""
C441: Roca Fingerprint Bloom 1E5 (NRSA28)
=========================================
Primitive : ROCA (CVE-2017-15361) weak prime structure p = k*M + (65537^a mod M)
Technique : test whether N mod q lies in <65537> mod q for small primes q | M
Target    : fixed-seed ROCA-structured moduli N = p*q_roca, five seeds
Verifier  : flags ROCA-structured modulus via subgroup membership on 5 of 5
Control   : uniform random RSA moduli: fails full ROCA subgroup test on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _is_prime, _next_prime

PRIMES_M = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
SUBGROUPS = {q: {pow(65537, a, q) for a in range(q)} for q in PRIMES_M}


def is_roca_candidate(n: int) -> bool:
    return all((n % q) in SUBGROUPS[q] for q in PRIMES_M)


def main() -> dict[str, int]:
    rng = seeded_rng(10441)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    big_m = 1
    for q in PRIMES_M:
        big_m *= q
    for _ in range(trials):
        a1, a2 = rng.randrange(60), rng.randrange(60)
        k1, k2 = rng.randrange(1, 1 << 20), rng.randrange(1, 1 << 20)
        while not _is_prime(k1 * big_m + pow(65537, a1, big_m)):
            k1 += 1
        while not _is_prime(k2 * big_m + pow(65537, a2, big_m)):
            k2 += 1
        p = k1 * big_m + pow(65537, a1, big_m)
        q = k2 * big_m + pow(65537, a2, big_m)
        if is_roca_candidate(p * q):
            recovered += 1
        # Control: uniform random RSA modulus (almost certainly outside <65537> mod some q)
        p_r = _next_prime(rng.getrandbits(48) | (1 << 47))
        q_r = _next_prime(rng.getrandbits(48) | (1 << 47))
        if is_roca_candidate(p_r * q_r):
            ctrl_false_pos += 1
    assert recovered == trials, f"C441 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C441 control had {ctrl_false_pos} false positives"
    print(f"C441 ROCA Fingerprint Bloom 1e5: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
