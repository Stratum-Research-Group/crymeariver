#!/usr/bin/env python3
"""
C632: ElGamal / DH Small-Subgroup Confinement & CRT Key Recovery
================================================================
Vulnerable behavior:
  A Diffie-Hellman / ElGamal peer computes `shared = pow(peer_pub, x, p)`
  without validating that `peer_pub` lies in the prime-order subgroup of
  order `q`. When `p - 1` has small smooth prime factors `r_i`, an active
  attacker sends generators `h_i` of order `r_i`, observes `h_i^x mod p`,
  solves each tiny discrete log for `x mod r_i`, and combines them via CRT
  to recover the private key `x`.

Fix:
  Validate `1 < peer_pub < p - 1` and `pow(peer_pub, q, p) == 1` before
  exponentiation (or use a safe-prime subgroup with cofactor clearing).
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
        if a % n == 0:
            continue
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


def crt(residues: list[int], moduli: list[int]) -> tuple[int, int]:
    M = 1
    for m in moduli:
        M *= m
    total = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        total = (total + r * Mi * pow(Mi, -1, m)) % M
    return total, M


def find_element_of_order(p: int, r: int) -> int:
    exp = (p - 1) // r
    for a in range(2, p):
        h = pow(a, exp, p)
        if h != 1 and pow(h, r, p) == 1:
            return h
    raise RuntimeError(f"No element of order {r}")


def vulnerable_dh_shared(peer_pub: int, x: int, p: int) -> int:
    return pow(peer_pub, x, p)


def fixed_dh_shared(peer_pub: int, x: int, p: int, q: int) -> int:
    if not (1 < peer_pub < p - 1):
        raise ValueError("Invalid public key range")
    if pow(peer_pub, q, p) != 1:
        raise ValueError("Public key not in prime-order subgroup")
    return pow(peer_pub, x, p)


def main():
    rng = seeded_rng(395)
    small_primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    smooth = math.prod(small_primes)
    # Find a prime p = 2 * q * smooth + 1 with prime q
    q = 1000003
    while True:
        if is_prime(q):
            p = 2 * q * smooth + 1
            if is_prime(p):
                break
        q += 2

    x = rng.randrange(2, q)

    # Attack: confine victim's exponentiation into each small subgroup r_i
    residues = []
    for r in small_primes:
        h = find_element_of_order(p, r)
        s = vulnerable_dh_shared(h, x, p)
        # Solve h^k == s (mod p) for k in [0, r)
        k = next(i for i in range(r) if pow(h, i, p) == s)
        residues.append(k)

    recovered_x, mod_prod = crt(residues, small_primes)
    assert mod_prod > q
    assert recovered_x == x, f"Expected x={x}, got {recovered_x}"

    # Fix: subgroup validation rejects every small-subgroup probe
    rejected = 0
    for r in small_primes:
        h = find_element_of_order(p, r)
        try:
            fixed_dh_shared(h, x, p, q)
        except ValueError:
            rejected += 1
    assert rejected == len(small_primes)

    # Legitimate prime-order element succeeds
    g = find_element_of_order(p, q)
    peer_y = rng.randrange(2, q)
    assert fixed_dh_shared(pow(g, peer_y, p), x, p, q) == pow(g, (x * peer_y) % q, p)

    print(f"c632_elgamal_small_subgroup_confinement: recovered x={recovered_x} via {len(small_primes)} small subgroups, fixed rejects all {rejected} PASS")
    return {"recovered_x": recovered_x, "subgroups": len(small_primes)}


if __name__ == "__main__":
    main()
