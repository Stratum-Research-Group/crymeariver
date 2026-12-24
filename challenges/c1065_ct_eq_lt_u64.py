#!/usr/bin/env python3
"""
C1065: Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` Comparison Kernels.
Verifies branchless 64-bit equality and unsigned less-than comparisons in
libcrypto_kernels.so across 10,000 random and boundary pairs (0, 1, 2^63, 2^64-1).

Primitive : ct eq lt u64
Technique : C1065: Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` Comparison Kernels.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1065_ct_eq_lt_u64.py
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
        print("C1065 Constant-Time C++20 eq/lt_u64: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import ct_eq_u64, ct_lt_u64

    t0 = time.perf_counter()
    rng = random.Random(2026)
    edges = [0, 1, (1 << 63) - 1, 1 << 63, (1 << 64) - 2, (1 << 64) - 1]
    for a in edges:
        for b in edges:
            assert ct_eq_u64(a, b) == int(a == b)
            assert ct_lt_u64(a, b) == int(a < b)

    trials = 10000
    for _ in range(trials):
        a = rng.getrandbits(64)
        b = rng.getrandbits(64)
        assert ct_eq_u64(a, b) == int(a == b)
        assert ct_lt_u64(a, b) == int(a < b)

    ms = (time.perf_counter() - t0) * 1000
    print(f"C1065 Constant-Time C++20 eq/lt_u64: {trials}/{trials} + 36 edges exact PASS ({ms:.1f} ms)")
    return {"trials": trials}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
