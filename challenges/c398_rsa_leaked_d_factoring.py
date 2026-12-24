#!/usr/bin/env python3
"""
C398: RSA Factoring from Leaked (N, e, d) via Square-Root of Unity
==================================================================
Given a leaked RSA private exponent `d` (without `p, q`), write
`k = e * d - 1 = 2^s * t` with `t` odd. For random `g in [2, N-2]`, repeated
squaring of `g^t mod N` finds a non-trivial square root of `1 mod N` with
probability >= 1/2 per trial, factoring 1024-bit `N` via `gcd(x - 1, N)`:
- Attack: `20/20` 1024-bit moduli factored from `(N, e, d)`.
- Control: Random wrong `d` fails to factor (`0/20`).

Primitive : rsa leaked d factoring
Technique : C398: RSA Factoring from Leaked (N, e, d) via Square-Root of Unity
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c398_rsa_leaked_d_factoring.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
import secrets
from cryptography.hazmat.primitives.asymmetric import rsa


def factor_from_ed(n: int, e: int, d: int, max_tries: int = 32) -> tuple[int, int] | None:
    k = e * d - 1
    if k <= 0:
        return None
    s = 0
    t = k
    while t % 2 == 0:
        t //= 2
        s += 1
    for _ in range(max_tries):
        g = secrets.randbelow(n - 3) + 2
        g_gcd = math.gcd(g, n)
        if 1 < g_gcd < n:
            return g_gcd, n // g_gcd
        x = pow(g, t, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s):
            y = pow(x, 2, n)
            if y == 1:
                p = math.gcd(x - 1, n)
                if 1 < p < n:
                    return p, n // p
                break
            x = y
    return None


def main():
    trials = 20
    factored = 0
    wrong_d_ctrl = 0

    for _ in range(trials):
        priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
        nums = priv.private_numbers()
        n, e, d = nums.public_numbers.n, nums.public_numbers.e, nums.d

        res = factor_from_ed(n, e, d)
        if res is not None and res[0] * res[1] == n:
            factored += 1

        wrong_d = secrets.randbelow(n - 2) + 2
        if factor_from_ed(n, e, wrong_d, max_tries=4) is not None:
            wrong_d_ctrl += 1

    print(
        f"c398_rsa_leaked_d_factoring: factored={factored}/{trials} (1024-bit), "
        f"wrong_d_ctrl={wrong_d_ctrl}/{trials}"
    )
    assert factored == trials
    assert wrong_d_ctrl == 0
    return {"factored": factored, "wrong_d_ctrl": wrong_d_ctrl}


if __name__ == "__main__":
    main()
