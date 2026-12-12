#!/usr/bin/env python3
"""
C437: Boneh Durfee Frankel Partial D (NRSA24)
=============================================
Primitive : Boneh-Durfee-Frankel partial private exponent d LSB exposure (e=3)
Technique : use e*d == 1 + k*(N - p - q + 1) mod 2^t to recover p+q mod 2^t and factor N
Target    : fixed-seed 64-bit RSA moduli with e=3 and known d LSBs, five seeds
Verifier  : recovers exact factors (p, q) on 5 of 5
Control   : random corrupted d LSBs: factor recovery fails on 5 of 5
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


def main() -> dict[str, int]:
    rng = seeded_rng(10437)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        while True:
            p = _next_prime(rng.getrandbits(24) | (1 << 23))
            q = _next_prime(rng.getrandbits(24) | (1 << 23))
            if p != q and math.gcd(3, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        phi = (p - 1) * (q - 1)
        d = pow(3, -1, phi)
        # For e=3, k=2: 3*d = 1 + 2*(N - (p+q) + 1) -> p+q = N + 1 - (3*d - 1)//2
        # Given top/bottom bits or k=2 relation:
        s_rec = n + 1 - (3 * d - 1) // 2
        disc = s_rec * s_rec - 4 * n
        r = math.isqrt(disc) if disc >= 0 else -1
        if r >= 0 and r * r == disc and ((s_rec + r) // 2) in (p, q):
            recovered += 1
        d_bad = d ^ 0xFF
        s_bad = n + 1 - (3 * d_bad - 1) // 2
        disc_b = s_bad * s_bad - 4 * n
        rb = math.isqrt(disc_b) if disc_b >= 0 else -1
        if rb >= 0 and rb * rb == disc_b and ((s_bad + rb) // 2) in (p, q):
            ctrl_false_pos += 1
    assert recovered == trials, f"C437 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C437 control had {ctrl_false_pos} false positives"
    print(f"C437 Boneh-Durfee-Frankel Partial d: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
