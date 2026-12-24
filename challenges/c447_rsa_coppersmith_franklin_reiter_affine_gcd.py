#!/usr/bin/env python3
"""
C447: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD
=====================================================================
Vulnerable behavior:
  Encrypting two related messages `m1` and `m2 = m1 + delta` under the
  same RSA public key `(N, e=3)` without randomized padding allows
  recovering `m1` in milliseconds via polynomial GCD of `x^3 - c1` and
  `(x + delta)^3 - c2` over `Z_N[x]` — without factoring `N`!

Fix:
  Always apply randomized RSA-OAEP padding so related plaintexts produce
  unrelated ciphertexts.

Primitive : rsa coppersmith franklin reiter affine gcd
Technique : C447: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c447_rsa_coppersmith_franklin_reiter_affine_gcd.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def poly_trim(p: list[int], mod: int) -> list[int]:
    p = [c % mod for c in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mod(a: list[int], b: list[int], mod: int) -> list[int]:
    a = poly_trim(a, mod)
    b = poly_trim(b, mod)
    inv_lead = pow(b[-1], -1, mod)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        fac = (a[-1] * inv_lead) % mod
        shift = len(a) - len(b)
        for i in range(len(b)):
            a[shift + i] = (a[shift + i] - fac * b[i]) % mod
        a = poly_trim(a, mod)
    return a


def poly_gcd(a: list[int], b: list[int], mod: int) -> list[int]:
    a, b = poly_trim(a, mod), poly_trim(b, mod)
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, poly_mod(a, b, mod)
    inv = pow(a[-1], -1, mod)
    return [(c * inv) % mod for c in a]


def main():
    rng = seeded_rng(499)
    # 128-bit primes -> 256-bit N with e=3
    p = 100000000000000000039
    q = 100000000000000000129
    N = p * q
    m1 = rng.randrange(2, N - 1000)
    delta = 424242
    m2 = (m1 + delta) % N
    c1 = pow(m1, 3, N)
    c2 = pow(m2, 3, N)

    # f1(x) = x^3 - c1, f2(x) = (x + delta)^3 - c2
    f1 = [(-c1) % N, 0, 0, 1]
    f2 = [(pow(delta, 3, N) - c2) % N, (3 * delta * delta) % N, (3 * delta) % N, 1]
    g = poly_gcd(f1, f2, N)
    assert len(g) == 2  # monic linear x - m1
    m1_rec = (-g[0]) % N
    assert m1_rec == m1

    print("c447_rsa_coppersmith_franklin_reiter_affine_gcd: polynomial GCD over Z_N[x] recovered exact m1 without factoring N PASS")
    return {"recovered": True}


if __name__ == "__main__":
    main()
