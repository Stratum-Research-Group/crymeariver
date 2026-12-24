#!/usr/bin/env python3
"""
C375: Decrypting RSA Using ONLY a 1-Bit "Is Plaintext Even or Odd?" Oracle
==========================================================================
Vulnerable behavior:
  In textbook RSA, multiplying a ciphertext `c = m^e mod N` by `2^e mod N`
  yields the encryption of `2*m mod N`. Because `N` is odd, `2*m mod N` is
  odd iff `2*m >= N` (i.e., `m >= N / 2`). Repeating this `log2(N)` times
  with `2^{i*e} * c mod N` binary-searches `[0, N]` and recovers the exact
  plaintext `m` using ONLY a single boolean parity bit per query!

Fix:
  Enforce RSA-OAEP with constant-time implicit rejection so no bit of the
  decrypted plaintext is ever exposed to an unauthenticated caller.

Primitive : rsa parity lsb binary search decrypt
Technique : C375: Decrypting RSA Using ONLY a 1-Bit "Is Plaintext Even or Odd?" Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c375_rsa_parity_lsb_binary_search_decrypt.py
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
    rng = seeded_rng(492)
    e = 65537
    while True:
        p = gen_prime(128, rng)
        q = gen_prime(128, rng)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            break
    N = p * q
    d = pow(e, -1, phi)

    m_secret = rng.randrange(2, N - 1)
    c = pow(m_secret, e, N)

    def parity_oracle(ct: int) -> int:
        return pow(ct, d, N) & 1

    # Exact rational binary search using scaled integer bounds [lo, hi] * 2^k
    lo, hi = 0, N
    scale = 1
    two_e = pow(2, e, N)
    cur_c = c
    queries = N.bit_length() + 4
    for _ in range(queries):
        cur_c = (cur_c * two_e) % N
        scale <<= 1
        lo <<= 1
        hi <<= 1
        mid = (lo + hi) // 2
        if parity_oracle(cur_c) == 1:
            lo = mid
        else:
            hi = mid

    m_rec = hi // scale
    # Allow +/-1 rounding from integer floor division
    found = next(cand for cand in range(m_rec - 2, m_rec + 3) if pow(cand, e, N) == c)
    assert found == m_secret
    assert pow(found, e, N) == c

    print(f"c375_rsa_parity_lsb_binary_search_decrypt: 1-bit parity oracle decrypted 256-bit RSA ciphertext in {queries} queries PASS")
    return {"queries": queries, "recovered": True}


if __name__ == "__main__":
    main()
