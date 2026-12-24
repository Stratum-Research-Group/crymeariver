#!/usr/bin/env python3
"""
C546: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery
=================================================================
Across 5 seeds with 128-bit RSA moduli N = p * q, demonstrates how submitting
x = N - 1 (order 2 in Z_N^*) to an unguarded Wesolowski VDF (T = 2^20) lets a
prover forge y = 1 and proof pi = 1 in O(1) time without performing T squarings,
contrasted with rejecting x in {0, 1, N-1} negative control (0/5).
Seeds: [585, 586, 587, 588, 589].

Primitive : vdf wesolowski small order element forgery
Technique : C546: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c546_vdf_wesolowski_small_order_element_forgery.py
Control   : see negative-control assertion in main()
"""

import hashlib
import random
from sympy import nextprime

KIND = "attack"
SEEDS = (585, 586, 587, 588, 589)
T_STEPS = 1 << 20


def wesolowski_verify(n: int, x: int, y: int, pi: int, t: int, reject_low_order: bool) -> bool:
    if reject_low_order and (x % n) in (0, 1, n - 1):
        return False
    ell = int.from_bytes(hashlib.sha256(f"{n}|{x}|{y}".encode()).digest()[:8], "big") | 1
    r = pow(2, t, ell)
    return (pow(pi, ell, n) * pow(x, r, n)) % n == y % n


def main() -> None:
    forged = 0
    guarded_forged = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        p = int(nextprime(rng.getrandbits(64) | (1 << 63)))
        q = int(nextprime(rng.getrandbits(64) | (1 << 63)))
        n = p * q

        # Since x = N - 1 has order 2 and T = 2^20 is even, x^(2^T) == 1 mod N,
        # and r = 2^T mod ell is even or odd: if pi = 1 and y = (N-1)^r mod N, O(1) forgery!
        x_bad = n - 1
        ell = int.from_bytes(hashlib.sha256(f"{n}|{x_bad}|1".encode()).digest()[:8], "big") | 1
        # Choose pi = 1 when r is even, or pi = x_bad when r is odd -> pi^ell * x_bad^r == 1 mod N!
        r = pow(2, T_STEPS, ell)
        pi_forge = 1 if (r % 2 == 0) else x_bad
        if wesolowski_verify(n, x_bad, 1, pi_forge, T_STEPS, reject_low_order=False):
            forged += 1

        if wesolowski_verify(n, x_bad, 1, pi_forge, T_STEPS, reject_low_order=True):
            guarded_forged += 1

    assert forged == len(SEEDS), f"Expected 5/5 Wesolowski low-order forgeries, got {forged}"
    assert guarded_forged == 0, f"Low-order guard must reject x = N - 1, got {guarded_forged}"
    print(f"c546_vdf_wesolowski_small_order_element_forgery: forged={forged}/5, guarded_ctrl={guarded_forged}/5 PASS")


if __name__ == "__main__":
    main()
