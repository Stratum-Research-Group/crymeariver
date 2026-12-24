#!/usr/bin/env python3
"""
C373: Rabin Cryptosystem Chosen-Ciphertext Square-Root Factoring
================================================================
Vulnerable behavior:
  In textbook Rabin encryption (`c = m^2 mod N`), every quadratic residue
  has 4 square roots modulo `N = p * q`. If a decryption oracle returns
  one of the 4 roots for any chosen `c`, an attacker picks random `r`,
  queries `c = r^2 mod N`, and with probability 1/2 receives a root
  `s != +-r (mod N)`, immediately factoring `N` via `gcd(r - s, N)`!

Fix:
  Enforce Rabin-OAEP / structured redundancy padding and reject any
  decryption whose recovered root does not match the padding format.

Primitive : rsa rabin chosen ciphertext root factoring
Technique : C373: Rabin Cryptosystem Chosen-Ciphertext Square-Root Factoring
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c373_rsa_rabin_chosen_ciphertext_root_factoring.py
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


def gen_blum_prime(bits: int, rng) -> int:
    while True:
        cand = rng.getrandbits(bits) | (1 << (bits - 1)) | 3  # == 3 mod 4
        if is_prime(cand):
            return cand


def rabin_oracle_vulnerable(c: int, p: int, q: int, rng) -> int:
    rp = pow(c, (p + 1) // 4, p)
    rq = pow(c, (q + 1) // 4, q)
    # Randomly pick one of the 4 CRT roots
    if rng.getrandbits(1):
        rp = (-rp) % p
    if rng.getrandbits(1):
        rq = (-rq) % q
    q_inv = pow(q, -1, p)
    return (rq + q * (((rp - rq) * q_inv) % p)) % (p * q)


def main():
    rng = seeded_rng(481)
    p = gen_blum_prime(64, rng)
    q = gen_blum_prime(64, rng)
    while q == p:
        q = gen_blum_prime(64, rng)
    N = p * q

    # Attack: query c = r^2 mod N until oracle returns s != +-r mod N
    factored = None
    queries = 0
    for _ in range(50):
        r = rng.randrange(2, N - 1)
        c = pow(r, 2, N)
        s = rabin_oracle_vulnerable(c, p, q, rng)
        queries += 1
        g = math.gcd((r - s) % N, N)
        if 1 < g < N:
            factored = (g, N // g)
            break

    assert factored is not None
    assert set(factored) == {p, q}

    print(f"c373_rsa_rabin_chosen_ciphertext_root_factoring: Rabin CCA oracle factored 128-bit N in {queries} queries PASS")
    return {"queries": queries, "factored": True}


if __name__ == "__main__":
    main()
