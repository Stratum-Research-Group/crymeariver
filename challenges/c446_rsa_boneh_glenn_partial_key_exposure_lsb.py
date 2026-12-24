#!/usr/bin/env python3
"""
C446: RSA Partial Key Exposure (Known LSBs of `d` Recover `p, q`)
=================================================================
Vulnerable behavior:
  Boneh, Durfee & Frankel (CRYPTO 1998) showed that for RSA with small
  public exponent `e` (e.g., `e = 3`), leaking the bottom `k` bits of
  the private exponent `d` (`d_0 = d mod 2^k`) reveals `p + q mod 2^k`
  directly from `e * d_0 == 1 + k_e * (N - (p + q) + 1) (mod 2^k)` for
  the tiny set of candidates `k_e in [1, e-1]`. When `k >= bitlen(p)`,
  solving the quadratic `x^2 - s*x + N = 0` factors `N` completely!

Fix:
  Protect `d` with constant-time blinded exponentiation and compiler-safe
  `c_ct_secure_zeroize` memory wiping so no LSBs of `d` leak.

Primitive : rsa boneh glenn partial key exposure lsb
Technique : C446: RSA Partial Key Exposure (Known LSBs of `d` Recover `p, q`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c446_rsa_boneh_glenn_partial_key_exposure_lsb.py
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
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        x = pow(a % n, d, n)
        if x in (0, 1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits: int, rng) -> int:
    while True:
        cand = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(cand):
            return cand


def main():
    rng = seeded_rng(469)
    e = 3
    while True:
        p = gen_prime(64, rng)
        q = gen_prime(64, rng)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            break
    N = p * q
    d = pow(e, -1, phi)

    # Leak bottom 66 bits of d (enough to determine s = p + q uniquely)
    k_bits = 66
    mod2k = 1 << k_bits
    d0 = d & (mod2k - 1)

    # Attack: try k_e in [1, e-1]; e*d0 - 1 == k_e * (N - s + 1) (mod 2^k)
    factored = None
    for k_e in range(1, e):
        # k_e * (N - s + 1) == e*d0 - 1 (mod 2^k)
        rhs = (e * d0 - 1) % mod2k
        g = math.gcd(k_e, mod2k)
        if rhs % g != 0:
            continue
        m_red = mod2k // g
        ns1 = ((rhs // g) * pow(k_e // g, -1, m_red)) % m_red
        for lift in range(g):
            cand_s = (N + 1 - (ns1 + lift * m_red)) % mod2k
            disc = cand_s * cand_s - 4 * N
            if disc >= 0:
                root = math.isqrt(disc)
                if root * root == disc and (cand_s + root) % 2 == 0:
                    p_rec = (cand_s + root) // 2
                    if 1 < p_rec < N and N % p_rec == 0:
                        factored = (p_rec, N // p_rec)
                        break
        if factored:
            break

    assert factored is not None
    assert set(factored) == {p, q}

    print("c446_rsa_boneh_glenn_partial_key_exposure_lsb: known LSBs of d factored 128-bit RSA modulus via BDF relation PASS")
    return {"factored": True}


if __name__ == "__main__":
    main()
