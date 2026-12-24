#!/usr/bin/env python3
"""
C1128: Flipping ONE Single Bit in RAM Factors a Full RSA Key (Bellcore CRT Fault)
================================================================================
Vulnerable behavior:
  In RSA-CRT signing, the signer computes `sp = m^{dp} mod p` and
  `sq = m^{dq} mod q`, then recombines via Garner's formula. If a single
  cosmic-ray / Rowhammer bit-flip perturbs `sq` (`sq' = sq ^ 1`) while
  `sp` remains intact, then `s'^e == m (mod p)` but `s'^e != m (mod q)`,
  so `gcd(s'^e - m, N) == p` — factoring the ENTIRE RSA modulus from ONE
  single faulty signature!

Fix:
  Always verify `pow(s, e, N) == m` before releasing any RSA-CRT signature.

Primitive : bellcore single bit fault factors rsa
Technique : C1128: Flipping ONE Single Bit in RAM Factors a Full RSA Key (Bellcore CRT Fault)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1128_bellcore_single_bit_fault_factors_rsa.py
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
    rng = seeded_rng(497)
    e = 65537
    while True:
        p = gen_prime(256, rng)
        q = gen_prime(256, rng)
        if p != q and math.gcd(e, (p - 1) * (q - 1)) == 1:
            break
    N = p * q
    dp = pow(e, -1, p - 1)
    dq = pow(e, -1, q - 1)
    qinv = pow(q, -1, p)

    m = rng.randrange(2, N - 1)
    sp = pow(m, dp, p)
    sq_faulty = pow(m, dq, q) ^ 1  # Single 1-bit RAM fault!
    h = ((sp - sq_faulty) * qinv) % p
    s_faulty = sq_faulty + h * q

    # Attack: 1 GCD call factors N completely!
    p_rec = math.gcd((pow(s_faulty, e, N) - m) % N, N)
    assert p_rec == p

    # Fix: verify-before-release catches the fault and suppresses output
    assert pow(s_faulty, e, N) != m

    print("c1128_bellcore_single_bit_fault_factors_rsa: 1-bit RAM fault in sq factored 512-bit RSA N in 1 GCD, verify-before-release fix blocks PASS")
    return {"factored": True}


if __name__ == "__main__":
    main()
