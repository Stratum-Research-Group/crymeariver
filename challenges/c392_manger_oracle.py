#!/usr/bin/env python3
"""
C392: RSA-OAEP Manger's Attack (1-Bit >= B Oracle) vs Uniform-Error Control.
Demonstrates recovering plaintext m on 512-bit RSA using Manger's 3-step
adaptive chosen-ciphertext attack against an oracle leaking (m_dec >= B),
paired with a uniform-error negative control.

Primitive : manger oracle
Technique : C392: RSA-OAEP Manger's Attack (1-Bit >= B Oracle) vs Uniform-Error Control.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c392_manger_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import random
import time
import sympy


def manger_attack(c: int, e: int, n: int, B: int, ge_B_oracle, max_queries: int = 5000) -> int | None:
    q = 0
    # Step 1: find f1 = 2^k such that f1 * m >= B
    f1 = 2
    while not ge_B_oracle((pow(f1, e, n) * c) % n):
        q += 1
        if q >= max_queries:
            return None
        f1 *= 2

    # Step 2: find f2 = floor((n + B) / B) * (f1 // 2) + ... such that f2 * m < n + B
    f2 = ((n + B) // B) * (f1 // 2)
    while ge_B_oracle((pow(f2, e, n) * c) % n):
        q += 1
        if q >= max_queries:
            return None
        f2 += f1 // 2

    # Step 3: narrow [m_min, m_max] via binary search
    m_min = (n + f2 - 1) // f2
    m_max = (n + B) // f2
    while m_max > m_min:
        q += 1
        if q >= max_queries:
            return None
        f_tmp = (2 * B) // (m_max - m_min)
        i = (f_tmp * m_min) // n
        f3 = (i * n + m_min - 1) // m_min
        if ge_B_oracle((pow(f3, e, n) * c) % n):
            m_min = (i * n + B + f3 - 1) // f3
        else:
            m_max = (i * n + B) // f3
    return m_min


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    e = 65537
    p = int(sympy.randprime(1 << 255, 1 << 256))
    q = int(sympy.randprime(1 << 255, 1 << 256))
    n = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    k_bytes = (n.bit_length() + 7) // 8
    B = 1 << (8 * (k_bytes - 1))

    def ge_B_oracle(ct: int) -> bool:
        return pow(ct, d, n) >= B

    trials = 5
    ok = 0
    for _ in range(trials):
        m = rng.randrange(B // 16, B - 1)
        c = pow(m, e, n)
        if manger_attack(c, e, n, B, ge_B_oracle) == m:
            ok += 1

    # Negative control: uniform-error oracle always returns False (no >= B leak)
    uniform_ctrl = 0
    for _ in range(trials):
        m = rng.randrange(B // 16, B - 1)
        c = pow(m, e, n)
        if manger_attack(c, e, n, B, lambda _ct: False, max_queries=200) == m:
            uniform_ctrl += 1

    assert ok == trials
    assert uniform_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C392 RSA-OAEP Manger >=B Oracle (512-bit): {ok}/{trials} recovered, uniform_err_ctrl={uniform_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
