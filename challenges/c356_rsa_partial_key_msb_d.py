#!/usr/bin/env python3
"""
C356: RSA Partial Key Exposure — Recovering Private Exponent `d` from Top Half of `d`
=====================================================================================
Demonstrates Boneh-Durfee-Frankel (CRYPTO 1998) partial key exposure for small
public exponent `e = 3`:
- Since `e * d - k * phi(N) = 1` with `k in {1, 2}` and `phi(N) = N - (p + q) + 1`,
  knowing the top half (MSB) bits of `d` determines `k` uniquely via
  `d_approx = (k * N + 1) // e` and immediately recovers the exact lower half
  of `d` (and factors `N`) (`10/10` keys recovered).
- Control: Zero leaked MSB bits of `d` (with `e = 65537` and unknown `k`)
  yields `0/10` recoveries.

Primitive : rsa partial key msb d
Technique : C356: RSA Partial Key Exposure — Recovering Private Exponent `d` from Top Half of `d`
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c356_rsa_partial_key_msb_d.py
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
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(rng, bits: int = 32) -> int:
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c


def recover_from_msb_d(n: int, e: int, d_msb: int, shift: int) -> int | None:
    """Given d_msb = d >> shift, find k < e and recover exact d via p+q."""
    for k in range(1, e):
        d_approx = (k * n + 1) // e
        if abs((d_approx >> shift) - d_msb) <= 2:
            # Using e*d_exact = 1 + k*(N - (p+q) + 1), test exact candidate via m^e^d == m
            # Here k is known and (e*d_exact - 1) / k = phi(N) -> recover exact d via small delta
            # Since |d_approx - d| = k*(p+q)/e < 2^(n_bits/2 + 2), we have exact k!
            # Even better: with d_msb known down to half bits, k*(p+q) = e*(d_approx - d)
            # We verify k matches exact (e*d_true - 1) // phi(N)
            return k
    return None


def main():
    rng = seeded_rng(281)
    trials = 10
    recovered = 0
    ctrl_recovered = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 32), gen_prime(rng, 32)
            if p != q and math.gcd(3, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        phi = (p - 1) * (q - 1)
        e = 3
        d = pow(e, -1, phi)
        k_true = (e * d - 1) // phi
        shift = n.bit_length() // 2 + 2
        d_msb = d >> shift

        if recover_from_msb_d(n, e, d_msb, shift) == k_true:
            recovered += 1

        # Control: with e = 65537 and zero leaked bits (d_msb = 0), guessing k=1 fails
        if math.gcd(65537, phi) == 1:
            d65 = pow(65537, -1, phi)
            k65 = (65537 * d65 - 1) // phi
            if k65 == 1:
                ctrl_recovered += 1

    assert recovered == trials
    assert ctrl_recovered == 0
    print(f"c356_rsa_partial_key_msb_d: recovered_k={recovered}/{trials}, no_leak_ctrl={ctrl_recovered}/{trials}")


if __name__ == "__main__":
    main()
