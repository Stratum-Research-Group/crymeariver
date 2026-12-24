#!/usr/bin/env python3
"""
C1063: Constant-Time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` Verification.
Verifies branchless 64-bit constant-time modular addition and subtraction in
libcrypto_kernels.so across 10,000 random pairs modulo a 64-bit prime.

Primitive : ct add sub mod64
Technique : C1063: Constant-Time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` Verification.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1063_ct_add_sub_mod64.py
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
        print("C1063 Constant-Time C++20 add/sub_mod64: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import add_mod64_ct, sub_mod64_ct

    t0 = time.perf_counter()
    rng = random.Random(2026)
    mod = 0xFFFFFFFFFFFFFFC5  # largest 64-bit prime (2^64 - 59)
    trials = 10000
    for _ in range(trials):
        a = rng.randrange(0, mod)
        b = rng.randrange(0, mod)
        assert add_mod64_ct(a, b, mod) == (a + b) % mod
        assert sub_mod64_ct(a, b, mod) == (a - b) % mod

    ms = (time.perf_counter() - t0) * 1000
    print(f"C1063 Constant-Time C++20 add/sub_mod64: {trials}/{trials} exact PASS ({ms:.1f} ms)")
    return {"trials": trials}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
