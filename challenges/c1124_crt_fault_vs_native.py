#!/usr/bin/env python3
"""
C1124: RSA-CRT Unguarded Fault Recovery vs Native C++20 Guarded Verification.
Demonstrates factoring N = p*q in 100/100 trials via gcd(m_fault - m, N) when
CRT decrypt lacks m^e == c verification, contrasted with 0/100 leaks under
libcrypto_kernels.so c_rsa_crt_decrypt_verified.

Primitive : crt fault vs native
Technique : C1124: RSA-CRT Unguarded Fault Recovery vs Native C++20 Guarded Verification.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1124_crt_fault_vs_native.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import math
import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C1124 RSA-CRT Fault vs Native Guard: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import pow_mod64_ct, rsa_crt_decrypt_verified

    t0 = time.perf_counter()
    rng = random.Random(2026)
    p, q, e = 1000000007, 1000000009, 65537
    n = p * q
    dp, dq, qinv = pow(e, -1, p - 1), pow(e, -1, q - 1), pow(q, -1, p)

    trials = 100
    unguarded_factored, guarded_leaks = 0, 0
    for _ in range(trials):
        m = rng.randrange(2, n - 1)
        ct = pow_mod64_ct(m, e, n)
        # Unguarded fault in mp: m_fault = mq + q * ((mp_fault - mq) * qinv mod p)
        mp_fault = (pow_mod64_ct(ct % p, dp, p) ^ 1) % p
        mq = pow_mod64_ct(ct % q, dq, q)
        h = ((mp_fault - mq) * qinv) % p
        m_fault = (mq + h * q) % n
        if math.gcd(abs(m_fault - m), n) == q:
            unguarded_factored += 1

        # Guarded C++20 kernel returns 0 on fault
        if rsa_crt_decrypt_verified(ct, p, q, dp ^ 1, dq, qinv, e) != 0:
            guarded_leaks += 1

    assert unguarded_factored == trials
    assert guarded_leaks == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C1124 RSA-CRT Fault vs Native Guard: unguarded={unguarded_factored}/{trials} factored, guarded_leaks={guarded_leaks}/{trials} PASS ({ms:.1f} ms)")
    return {"unguarded_factored": unguarded_factored, "guarded_leaks": guarded_leaks}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
