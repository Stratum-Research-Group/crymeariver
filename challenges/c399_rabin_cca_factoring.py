#!/usr/bin/env python3
"""
C399: Rabin (e = 2) Chosen-Ciphertext Factoring Attack
======================================================
In the Rabin cryptosystem (`c = m^2 mod N` with `p, q ≡ 3 mod 4`), every
quadratic residue has 4 square roots `{±a, ±b}` mod `N`.
- An attacker picks random `r`, submits `c = r^2 mod N` to a decryption oracle
  returning a random root `x` of `c`. With probability 1/2, `x ≢ ±r (mod N)`,
  and `gcd(r - x, N)` immediately factors 1024-bit `N` (`20/20` factored).
- Control: A redundancy-checking oracle rejects random `r^2 mod N` inputs that
  lack a valid 64-bit magic suffix (`0/20` factored).

Primitive : rabin cca factoring
Technique : C399: Rabin (e = 2) Chosen-Ciphertext Factoring Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c399_rabin_cca_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
import secrets
from cryptography.hazmat.primitives.asymmetric import rsa


def gen_blum_modulus(bits: int = 1024) -> tuple[int, int, int]:
    while True:
        priv = rsa.generate_private_key(public_exponent=65537, key_size=bits)
        nums = priv.private_numbers()
        p, q = nums.p, nums.q
        if p % 4 == 3 and q % 4 == 3:
            return p * q, p, q


def rabin_roots(c: int, p: int, q: int) -> list[int]:
    n = p * q
    mp = pow(c, (p + 1) // 4, p)
    mq = pow(c, (q + 1) // 4, q)
    yp = pow(p, -1, q)
    yq = pow(q, -1, p)
    r1 = (yp * p * mq + yq * q * mp) % n
    r2 = (n - r1) % n
    r3 = (yp * p * mq - yq * q * mp) % n
    r4 = (n - r3) % n
    return [r1, r2, r3, r4]


def main():
    trials = 20
    factored = 0
    padded_ctrl = 0
    magic = 0xDEADBEEFCAFEBABE

    n, p, q = gen_blum_modulus(1024)
    for _ in range(trials):
        # Attack: unpadded Rabin oracle returns random root -> factors N in ~2 queries
        got = False
        for _ in range(32):
            r = secrets.randbelow(n - 2) + 2
            c = pow(r, 2, n)
            x = secrets.choice(rabin_roots(c, p, q))
            g = math.gcd(r - x, n)
            if 1 < g < n:
                got = True
                break
        if got:
            factored += 1

        # Control: oracle only returns a root if its low 64 bits equal `magic`
        r_c = secrets.randbelow(n - 2) + 2
        roots = rabin_roots(pow(r_c, 2, n), p, q)
        valid_roots = [rt for rt in roots if (rt & ((1 << 64) - 1)) == magic]
        if valid_roots:
            g = math.gcd(r_c - valid_roots[0], n)
            if 1 < g < n:
                padded_ctrl += 1

    print(
        f"c399_rabin_cca_factoring: factored={factored}/{trials} (1024-bit), "
        f"padded_oracle_ctrl={padded_ctrl}/{trials}"
    )
    assert factored == trials
    assert padded_ctrl == 0
    return {"factored": factored, "padded_ctrl": padded_ctrl}


if __name__ == "__main__":
    main()
