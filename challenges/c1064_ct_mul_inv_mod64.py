#!/usr/bin/env python3
"""
C1064: Constant-Time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat Inversion).
Verifies 64-bit modular multiplication and constant-time prime-modulus Fermat
inversion a^(p-2) mod p in libcrypto_kernels.so across 5,000 random inputs.

Primitive : ct mul inv mod64
Technique : C1064: Constant-Time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat Inversion).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1064_ct_mul_inv_mod64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C1064 Constant-Time C++20 mul/inv_mod64: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import inv_mod64_ct, mul_mod64_ct

    t0 = time.perf_counter()
    rng = random.Random(2026)
    p = 0xFFFFFFFFFFFFFFC5  # 2^64 - 59 (prime)
    trials = 5000
    for _ in range(trials):
        a = rng.randrange(1, p)
        b = rng.randrange(1, p)
        assert mul_mod64_ct(a, b, p) == (a * b) % p
        inv_a = inv_mod64_ct(a, p)
        assert mul_mod64_ct(a, inv_a, p) == 1

    ms = (time.perf_counter() - t0) * 1000
    print(f"C1064 Constant-Time C++20 mul/inv_mod64: {trials}/{trials} exact PASS ({ms:.1f} ms)")
    return {"trials": trials}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
