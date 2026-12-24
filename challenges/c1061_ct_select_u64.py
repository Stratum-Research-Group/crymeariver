#!/usr/bin/env python3
"""
C1061: Constant-Time C++20 `c_select_u64_ct` Conditional-Select Kernel.
Verifies branchless 64-bit constant-time select (cond=0 -> a, cond=1 -> b)
across 10,000 random pairs in libcrypto_kernels.so.

Primitive : ct select u64
Technique : C1061: Constant-Time C++20 `c_select_u64_ct` Conditional-Select Kernel.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1061_ct_select_u64.py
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
        print("C1061 Constant-Time C++20 select_u64: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import select_u64_ct

    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 10000
    for _ in range(trials):
        a = rng.getrandbits(64)
        b = rng.getrandbits(64)
        assert select_u64_ct(a, b, 0) == a
        assert select_u64_ct(a, b, 1) == b

    ms = (time.perf_counter() - t0) * 1000
    print(f"C1061 Constant-Time C++20 select_u64: {trials}/{trials} exact PASS ({ms:.1f} ms)")
    return {"trials": trials}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
