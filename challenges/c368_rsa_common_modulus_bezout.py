#!/usr/bin/env python3
"""
C368: RSA Multi-Recipient Common-Modulus Bezout Recovery (`gcd(e_1, e_2) = 1`)
==============================================================================
Demonstrates why two RSA recipients MUST NEVER share the same modulus `N`:
- Encrypting the same message `m` to `(N, e_1)` and `(N, e_2)` with
  `gcd(e_1, e_2) = 1` lets an eavesdropper solve `u * e_1 + v * e_2 = 1` via
  extended GCD and recover `m = c_1^u * c_2^v (mod N)` without knowing `d_1`
  or `d_2` (`20/20` recovered).
- Control: Distinct RSA moduli `N_1 != N_2` per recipient prevent Bezout
  common-modulus recovery (`0/20`).

Primitive : rsa common modulus bezout
Technique : C368: RSA Multi-Recipient Common-Modulus Bezout Recovery (`gcd(e_1, e_2) = 1`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c368_rsa_common_modulus_bezout.py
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
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def main():
    rng = seeded_rng(388)
    trials = 20
    recovered_shared_n = 0
    recovered_distinct_n = 0
    e1, e2 = 17, 65537
    g, u, v = egcd(e1, e2)
    assert g == 1

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 24), gen_prime(rng, 24)
            phi = (p - 1) * (q - 1)
            if p != q and math.gcd(e1, phi) == 1 and math.gcd(e2, phi) == 1:
                break
        n1 = p * q
        m = rng.randrange(2, n1 - 1)
        while math.gcd(m, n1) != 1:
            m = rng.randrange(2, n1 - 1)

        c1 = pow(m, e1, n1)
        c2 = pow(m, e2, n1)
        term1 = pow(c1, u, n1) if u >= 0 else pow(pow(c1, -1, n1), -u, n1)
        term2 = pow(c2, v, n1) if v >= 0 else pow(pow(c2, -1, n1), -v, n1)
        if (term1 * term2) % n1 == m:
            recovered_shared_n += 1

        # Control: distinct modulus n2 != n1
        while True:
            p2, q2 = gen_prime(rng, 24), gen_prime(rng, 24)
            if p2 != q2 and p2 * q2 != n1:
                break
        n2 = p2 * q2
        c2_sep = pow(m % n2, e2, n2)
        if math.gcd(c2_sep, n1) == 1:
            t2_sep = pow(c2_sep, v, n1) if v >= 0 else pow(pow(c2_sep, -1, n1), -v, n1)
            if (term1 * t2_sep) % n1 == m:
                recovered_distinct_n += 1

    assert recovered_shared_n == trials and recovered_distinct_n == 0
    print(f"c368_rsa_common_modulus_bezout: recovered_shared={recovered_shared_n}/{trials}, distinct_n_ctrl={recovered_distinct_n}/{trials}")


if __name__ == "__main__":
    main()
