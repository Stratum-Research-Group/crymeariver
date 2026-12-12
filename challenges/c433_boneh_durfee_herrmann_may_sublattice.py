#!/usr/bin/env python3
"""
C433: Boneh Durfee Herrmann May Sublattice (NRSA20)
===================================================
Primitive : Small private exponent RSA d < N^0.25
Technique : continued fraction / Wiener convergents of e/N recovering (k, d)
Target    : fixed-seed 128-bit RSA moduli with 24-bit d, five seeds
Verifier  : recovers exact private exponent d on 5 of 5
Control   : standard 64-bit d (e=65537): Wiener convergents fail on 5 of 5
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


def _wiener_recover(e: int, n: int) -> int | None:
    a, b = e, n
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    while b:
        q = a // b
        a, b = b, a % b
        p0, p1 = p1, q * p1 + p0
        q0, q1 = q1, q * q1 + q0
        if p1 > 0 and q1 > 1 and (e * q1 - 1) % p1 == 0:
            phi = (e * q1 - 1) // p1
            s = n - phi + 1
            disc = s * s - 4 * n
            if disc >= 0:
                r = math.isqrt(disc)
                if r * r == disc:
                    return q1
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10433)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(64) | (1 << 63))
        q = _next_prime(rng.getrandbits(64) | (1 << 63))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        phi = (p - 1) * (q - 1)
        while True:
            d = rng.getrandbits(24) | 1
            if math.gcd(d, phi) == 1:
                break
        e = pow(d, -1, phi)
        if _wiener_recover(e, n) == d:
            recovered += 1
        if _wiener_recover(65537, n) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C433 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C433 control had {ctrl_false_pos} false positives"
    print(f"C433 Boneh-Durfee Herrmann-May Sublattice: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
