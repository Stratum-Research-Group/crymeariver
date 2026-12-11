#!/usr/bin/env sage
"""
C328: Coppersmith Stereotyped-Message RSA Attack (e = 3, 1024-bit).
Recovers an unknown 64-bit suffix x_0 from c = (M_known + x_0)^3 mod N using
univariate Coppersmith small_roots(), plus a 512-bit unknown-suffix negative
control (above the N^(1/3) ≈ 341-bit bound) where small_roots() returns 0/5.
"""

import time
from sage.all import ZZ, Zmod, PolynomialRing, next_prime, set_random_seed

set_random_seed(2026)
KIND = "attack"


def stereotyped_test(bits: int = 1024, unknown_bits: int = 64, trials: int = 5):
    ok = 0
    for _ in range(trials):
        p = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        q = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        N = p * q
        e = 3
        m_known = (ZZ.random_element(1 << (bits - 10), 1 << (bits - 2)) >> unknown_bits) << unknown_bits
        x0 = ZZ.random_element(1, 1 << unknown_bits)
        c = power_mod(m_known + x0, e, N)

        R = PolynomialRing(Zmod(N), names=("x",))
        x = R.gen(0)
        f = (m_known + x) ** e - c
        roots = f.small_roots(X=1 << unknown_bits, beta=1.0)
        if x0 in roots:
            ok += 1
    return ok


t0 = time.time()
ok_small = stereotyped_test(bits=1024, unknown_bits=64, trials=5)
ok_ctrl = stereotyped_test(bits=1024, unknown_bits=512, trials=5)
assert ok_small == 5 and ok_ctrl == 0, f"C328 failed: {ok_small}/5, ctrl={ok_ctrl}/5"
ms = (time.time() - t0) * 1000
print(f"C328 Coppersmith Stereotyped (1024-bit, e=3): 64-bit={ok_small}/5 recovered, 512-bit_ctrl={ok_ctrl}/5 ({ms:.1f} ms)")
