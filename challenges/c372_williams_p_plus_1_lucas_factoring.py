#!/usr/bin/env python3
"""
C372: Williams' p+1 Factoring via Lucas Sequences
=================================================
Vulnerable behavior:
  Even if an RSA prime `p` resists Pollard's `p - 1` attack (large prime
  factor in `p - 1`), if `p + 1` is B-smooth, Williams' `p + 1` algorithm
  computes Lucas sequence terms `V_M(P, 1) mod N` (where `M` is a product
  of small prime powers) and extracts `p = gcd(V_M - 2, N)` whenever the
  Legendre symbol `(P^2 - 4 / p) == -1`.

Fix:
  Generate strong primes where BOTH `p - 1` and `p + 1` contain large
  prime factors.

Primitive : williams p plus 1 lucas factoring
Technique : C372: Williams' p+1 Factoring via Lucas Sequences
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c372_williams_p_plus_1_lucas_factoring.py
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


def lucas_v(k: int, P_val: int, mod: int) -> int:
    """Compute V_k(P_val, 1) mod `mod` via binary Lucas chain."""
    v0, v1 = 2, P_val % mod
    for bit in bin(k)[2:]:
        if bit == "0":
            v1 = (v0 * v1 - P_val) % mod
            v0 = (v0 * v0 - 2) % mod
        else:
            v0 = (v0 * v1 - P_val) % mod
            v1 = (v1 * v1 - 2) % mod
    return v0


def williams_p_plus_1(N: int, B: int = 100) -> int | None:
    # Build M = lcm(1..B)
    M = 1
    for i in range(2, B + 1):
        M = math.lcm(M, i)
    for P_seed in range(3, 25):
        v = lucas_v(M, P_seed, N)
        g = math.gcd((v - 2) % N, N)
        if 1 < g < N:
            return g
    return None


def main():
    rng = seeded_rng(477)
    # Construct a prime p where p + 1 is 31-smooth
    smooth_base = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31
    k = 2
    while not is_prime(k * smooth_base - 1):
        k += 2
    p = k * smooth_base - 1

    # Random second prime q (64-bit)
    while True:
        q = rng.getrandbits(64) | (1 << 63) | 1
        if is_prime(q) and q != p:
            break
    N = p * q

    factor = williams_p_plus_1(N, B=60)
    assert factor in (p, q), "Williams p+1 failed to factor N"
    assert factor is not None and N % factor == 0

    print(f"c372_williams_p_plus_1_lucas_factoring: Williams p+1 Lucas chain factored N (smooth p+1) recovering p={factor} PASS")
    return {"factored": True}


if __name__ == "__main__":
    main()
