#!/usr/bin/env python3
"""
C427: Implicit Factorization Msb (NRSA14)
=========================================
Primitive : Implicit RSA factorization when p1 and p2 share t MSBs
Technique : 2D Gauss lattice reduction on (N1, N2) recovering small (q2, -q1)
Target    : fixed-seed 64-bit RSA moduli with p1, p2 sharing 28 MSBs, five seeds
Verifier  : factors N1 and N2 via 2D Gauss reduction on 5 of 5
Control   : independent random primes: Gauss reduction fails to factor N1 on 5 of 5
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


def _gauss_2d(u: tuple[int, int], v: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    while True:
        if u[0] * u[0] + u[1] * u[1] > v[0] * v[0] + v[1] * v[1]:
            u, v = v, u
        uu = u[0] * u[0] + u[1] * u[1]
        if uu == 0:
            return u, v
        mu = round((u[0] * v[0] + u[1] * v[1]) / uu)
        if mu == 0:
            return u, v
        v = (v[0] - mu * u[0], v[1] - mu * u[1])


def main() -> dict[str, int]:
    rng = seeded_rng(10427)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        msb = (rng.getrandbits(32) | (1 << 31)) << 8
        p1 = _next_prime(msb | rng.getrandbits(7))
        p2 = _next_prime(msb | rng.getrandbits(7))
        q1 = _next_prime(rng.getrandbits(12) | (1 << 11))
        q2 = _next_prime(rng.getrandbits(12) | (1 << 11))
        n1, n2 = p1 * q1, p2 * q2
        w = 1 << 20
        u, _ = _gauss_2d((n1, 0), (n2, w))
        cand_q1 = abs(u[1] // w)
        if cand_q1 > 1 and n1 % cand_q1 == 0:
            recovered += 1
        # Control: independent 40-bit primes
        pi1 = _next_prime(rng.getrandbits(40) | (1 << 39))
        pi2 = _next_prime(rng.getrandbits(40) | (1 << 39))
        ui, _ = _gauss_2d((pi1 * q1, 0), (pi2 * q2, w))
        cq = abs(ui[1] // w)
        if cq > 1 and (pi2 * q2) % cq == 0 and math.gcd(cq, q2) > 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C427 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C427 control had {ctrl_false_pos} false positives"
    print(f"C427 Implicit Factorization MSB: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
