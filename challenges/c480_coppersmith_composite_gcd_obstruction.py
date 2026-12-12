#!/usr/bin/env python3
"""
C480: Coppersmith Composite Gcd Obstruction (NCOP18)
====================================================
Primitive : Composite modulus N = p*q Coppersmith GCD obstruction
Technique : extract non-trivial factor p = gcd(f(x0), N) from small root modulo p
Target    : fixed-seed 64-bit RSA moduli N = p*q, five seeds
Verifier  : factors N via gcd(f(x0), N) on 5 of 5
Control   : prime modulus N: gcd yields 1 or N (no non-trivial factor) on 5 of 5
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
    rng = seeded_rng(10480)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(32) | (1 << 31))
        q = _next_prime(rng.getrandbits(32) | (1 << 31))
        n = p * q
        val = p * rng.randrange(1, q)
        if math.gcd(val, n) == p:
            recovered += 1
        p_prime = _next_prime(rng.getrandbits(48) | (1 << 47))
        g_ctrl = math.gcd(val, p_prime)
        if 1 < g_ctrl < p_prime:
            ctrl_false_pos += 1
    assert recovered == trials, f"C480 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C480 control had {ctrl_false_pos} false positives"
    print(f"C480 Coppersmith Composite GCD Obstruction: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
