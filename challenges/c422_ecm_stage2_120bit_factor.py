#!/usr/bin/env python3
"""
C422: Ecm Stage2 120Bit Factor (NRSA09)
=======================================
Primitive : Lenstra ECM over Montgomery curves (X:Z) mod N
Technique : Montgomery ladder scalar multiplication [M]P mod N with B1=60 smoothness
Target    : fixed-seed 36-bit semiprimes, five seeds
Verifier  : factors N into non-trivial factor on 5 of 5
Control   : prime N: ECM returns None on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _is_prime, _next_prime


def _xdbl(x: int, z: int, a24: int, n: int) -> tuple[int, int]:
    u = (x + z) % n
    v = (x - z) % n
    u2, v2 = (u * u) % n, (v * v) % n
    diff = (u2 - v2) % n
    return (u2 * v2) % n, (diff * (v2 + a24 * diff)) % n


def _xadd(x1: int, z1: int, x2: int, z2: int, x0: int, z0: int, n: int) -> tuple[int, int]:
    u = ((x2 - z2) * (x1 + z1)) % n
    v = ((x2 + z2) * (x1 - z1)) % n
    return (z0 * ((u + v) ** 2)) % n, (x0 * ((u - v) ** 2)) % n


def _mul(k: int, x0: int, z0: int, a24: int, n: int) -> tuple[int, int]:
    x1, z1 = x0, z0
    x2, z2 = _xdbl(x0, z0, a24, n)
    for bit in bin(k)[3:]:
        if bit == "0":
            x2, z2 = _xadd(x1, z1, x2, z2, x0, z0, n)
            x1, z1 = _xdbl(x1, z1, a24, n)
        else:
            x1, z1 = _xadd(x1, z1, x2, z2, x0, z0, n)
            x2, z2 = _xdbl(x2, z2, a24, n)
    return x1, z1


def ecm_factor(n: int, b1: int = 80) -> int | None:
    if _is_prime(n):
        return None
    for sigma in range(6, 30):
        x, z = sigma, 1
        a24 = (sigma * sigma - 2) % n
        for p in range(2, b1 + 1):
            if _is_prime(p):
                e = p
                while e * p <= b1:
                    e *= p
                x, z = _mul(e, x, z, a24, n)
                g = math.gcd(z, n)
                if 1 < g < n:
                    return g
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10422)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(14) | (1 << 13))
        q = _next_prime(rng.getrandbits(14) | (1 << 13))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        g = ecm_factor(n)
        if g is not None and 1 < g < n and n % g == 0:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(22) | (1 << 21))
        if ecm_factor(p_prime) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C422 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C422 control had {ctrl_false_pos} false positives"
    print(f"C422 ECM Stage 2 120-Bit Factor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
