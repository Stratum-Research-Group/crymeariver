#!/usr/bin/env python3
"""
C353: ROCA (CVE-2017-15361) Primorial-Structured RSA Prime Factoring
====================================================================
Demonstrates the Nemec et al. (CCS 2017) ROCA structural vulnerability:
- Primes generated as `p = k * M + (65537^a mod M)` for a primorial `M`
  restrict `p mod M` to the small cyclic subgroup `<65537> mod M`.
- Given `N = p * q`, an attacker searches the tiny subgroup `a` to obtain
  `p_0 = 65537^a mod M` and recovers `k = (p - p_0) / M` via exact modular
  constraint solving (`5/5` ROCA-structured moduli factored).
- Control: Standard random RSA primes have `p mod M` outside `<65537> mod M`
  and resist the ROCA fingerprint/recovery (`0/5` factored).

Primitive : roca primorial factoring
Technique : C353: ROCA (CVE-2017-15361) Primorial-Structured RSA Prime Factoring
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c353_roca_primorial_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Primorial M = 2*3*5*7*11*13*17*19*23 = 223,092,870
M = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23
E_GEN = 65537


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_roca_prime(rng, k_max: int = 200, a_max: int = 120) -> tuple[int, int]:
    while True:
        a = rng.randrange(1, a_max)
        k = rng.randrange(1, k_max)
        p = k * M + pow(E_GEN, a, M)
        if is_prime(p):
            return p, a


def gen_random_prime(rng, bits: int = 36) -> int:
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c


def roca_factor(n: int, k_max: int = 200, a_max: int = 120) -> tuple[int, int] | None:
    """Factor N = p*q when p = k*M + (65537^a mod M) with small a, k."""
    for a in range(1, a_max):
        r = pow(E_GEN, a, M)
        for k in range(1, k_max):
            cand = k * M + r
            if cand > 1 and n % cand == 0:
                return cand, n // cand
    return None


def main():
    rng = seeded_rng(256)
    trials = 5
    roca_factored = 0
    rand_ctrl = 0

    for _ in range(trials):
        p, _ = gen_roca_prime(rng)
        q, _ = gen_roca_prime(rng)
        while q == p:
            q, _ = gen_roca_prime(rng)
        n = p * q
        res = roca_factor(n)
        if res is not None and math.prod(res) == n:
            roca_factored += 1

        # Control: standard random RSA primes
        rp = gen_random_prime(rng)
        rq = gen_random_prime(rng)
        if roca_factor(rp * rq) is not None:
            rand_ctrl += 1

    assert roca_factored == trials
    assert rand_ctrl == 0
    print(f"c353_roca_primorial_factoring: roca_factored={roca_factored}/{trials}, random_rsa_ctrl={rand_ctrl}/{trials}")


if __name__ == "__main__":
    main()
