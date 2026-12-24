#!/usr/bin/env python3
"""
C400: RSA-2048 Closed-Form Factoring from Leaked phi(N)
=======================================================
Given `(N, phi(N))`, we have `p + q = N - phi(N) + 1` and `p * q = N`, so `p, q`
are the exact integer roots of `x^2 - S*x + N = 0`, solved in `< 1 ms` via
`p, q = (S ± isqrt(S^2 - 4*N)) // 2`:
- Attack: `20/20` 2048-bit RSA moduli factored in closed form.
- Control: Random wrong `phi` values fail (`0/20` factored).

Primitive : rsa leaked phi factoring
Technique : C400: RSA-2048 Closed-Form Factoring from Leaked phi(N)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c400_rsa_leaked_phi_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
import secrets
from cryptography.hazmat.primitives.asymmetric import rsa


def factor_from_phi(n: int, phi: int) -> tuple[int, int] | None:
    s = n - phi + 1
    disc = s * s - 4 * n
    if disc < 0:
        return None
    root = math.isqrt(disc)
    if root * root != disc:
        return None
    p = (s + root) // 2
    q = (s - root) // 2
    if p > 1 and q > 1 and p * q == n:
        return p, q
    return None


def main():
    trials = 20
    factored = 0
    wrong_phi_ctrl = 0

    for _ in range(trials):
        priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        nums = priv.private_numbers()
        n, p, q = nums.public_numbers.n, nums.p, nums.q
        phi = (p - 1) * (q - 1)

        res = factor_from_phi(n, phi)
        if res is not None and res[0] * res[1] == n:
            factored += 1

        wrong_phi = phi ^ (secrets.randbelow(1 << 64) + 1)
        if factor_from_phi(n, wrong_phi) is not None:
            wrong_phi_ctrl += 1

    print(
        f"c400_rsa_leaked_phi_factoring: factored={factored}/{trials} (2048-bit), "
        f"wrong_phi_ctrl={wrong_phi_ctrl}/{trials}"
    )
    assert factored == trials
    assert wrong_phi_ctrl == 0
    return {"factored": factored, "wrong_phi_ctrl": wrong_phi_ctrl}


if __name__ == "__main__":
    main()
