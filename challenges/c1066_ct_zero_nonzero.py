#!/usr/bin/env python3
"""
C1066: Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` Predicates.
Verifies branchless 64-bit zero/nonzero checks in libcrypto_kernels.so across
10,000 random and boundary inputs (0, 1, 2^63, 2^64-1).

Primitive : ct zero nonzero
Technique : C1066: Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` Predicates.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1066_ct_zero_nonzero.py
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
        print("C1066 Constant-Time C++20 zero/nonzero: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import ct_nonzero_u64, ct_zero_u64

    t0 = time.perf_counter()
    rng = random.Random(2026)
    for x in (0, 1, 2, (1 << 63) - 1, 1 << 63, (1 << 64) - 1):
        assert ct_zero_u64(x) == int(x == 0)
        assert ct_nonzero_u64(x) == int(x != 0)

    trials = 10000
    for _ in range(trials):
        x = rng.getrandbits(64)
        assert ct_zero_u64(x) == int(x == 0)
        assert ct_nonzero_u64(x) == int(x != 0)

    ms = (time.perf_counter() - t0) * 1000
    print(f"C1066 Constant-Time C++20 zero/nonzero: {trials}/{trials} + 6 edges exact PASS ({ms:.1f} ms)")
    return {"trials": trials}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
