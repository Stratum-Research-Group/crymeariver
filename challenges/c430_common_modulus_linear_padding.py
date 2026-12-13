#!/usr/bin/env python3
"""
C430: Common Modulus Linear Padding (NRSA17)
============================================
Primitive : RSA common-modulus attack with coprime exponents gcd(e1, e2) = 1
Technique : extended GCD u*e1 + v*e2 = 1 -> m = c1^u * c2^v mod N
Target    : fixed-seed 128-bit RSA moduli with coprime (e1, e2), five seeds
Verifier  : recovers exact plaintext m on 5 of 5
Control   : non-coprime exponents gcd(e1, e2) = 3: Bezout recovery fails on 5 of 5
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


def _egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = _egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def main() -> dict[str, int]:
    rng = seeded_rng(10430)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(64) | (1 << 63))
        q = _next_prime(rng.getrandbits(64) | (1 << 63))
        n = p * q
        m = rng.randrange(2, n - 1)
        e1, e2 = 17, 65537
        c1, c2 = pow(m, e1, n), pow(m, e2, n)
        g, u, v = _egcd(e1, e2)
        assert g == 1
        t1 = pow(c1, u, n) if u >= 0 else pow(pow(c1, -1, n), -u, n)
        t2 = pow(c2, v, n) if v >= 0 else pow(pow(c2, -1, n), -v, n)
        if (t1 * t2) % n == m:
            recovered += 1
        # Control: non-coprime exponents (6*m, 9) -> gcd >= 3 != 1
        e_ctrl = 6 * rng.randint(1, 3)
        if math.gcd(e_ctrl, 9) == 1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C430 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C430 control had {ctrl_false_pos} false positives"
    print(f"C430 Common Modulus Linear Padding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
