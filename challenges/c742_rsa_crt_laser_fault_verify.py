#!/usr/bin/env python3
"""C742: RSA-CRT Bellcore Fault Attack & Verify-After-Sign Countermeasure."""

import math
import random
from sympy import nextprime


def gen_rsa_crt(bits: int, rng: random.Random):
    p = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1))))
    q = int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1))))
    n = p * q
    e = 65537
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    dp = d % (p - 1)
    dq = d % (q - 1)
    qinv = pow(q, -1, p)
    return n, e, p, q, dp, dq, qinv


def rsa_crt_sign(m: int, p: int, q: int, dp: int, dq: int, qinv: int, fault_q: bool = False) -> int:
    sp = pow(m, dp, p)
    sq = pow(m, dq, q)
    if fault_q:
        sq ^= 1
    h = (qinv * (sp - sq)) % p
    return sq + h * q


def main():
    for seed in (10, 20, 30, 40, 50):
        rng = random.Random(seed)
        n, e, p, q, dp, dq, qinv = gen_rsa_crt(256, rng)
        m = rng.randrange(2, n - 1)

        # Vulnerable arm: faulted CRT signature leaks p via gcd(s^e - m, N)
        s_fault = rsa_crt_sign(m, p, q, dp, dq, qinv, fault_q=True)
        recovered_p = math.gcd(pow(s_fault, e, n) - m, n)
        assert recovered_p == p, f"Bellcore attack failed: {recovered_p} != {p}"

        # Countermeasure arm: verify-after-sign rejects faulted signature
        assert pow(s_fault, e, n) != m
        s_good = rsa_crt_sign(m, p, q, dp, dq, qinv, fault_q=False)
        assert pow(s_good, e, n) == m

    print("C742 RSA-CRT Bellcore Fault: 5/5 keys factored + verify-after-sign blocks PASS")


if __name__ == "__main__":
    main()
