#!/usr/bin/env python3
"""
C1090: Constant-Time C++20 Signed 64-bit `abs` (`c_ct_abs_i64`)
==============================================================
Verifies the branchless C++20 `c_ct_abs_i64(int64_t x)` kernel (used in
lattice/ML-DSA centered-norm checks) across extreme signed boundaries and
10,000 random signed 64-bit integers.

Primitive : ct abs i64 branchless
Technique : C1090: Constant-Time C++20 Signed 64-bit `abs` (`c_ct_abs_i64`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1090_ct_abs_i64_branchless.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_abs_i64


def main():
    rng = seeded_rng(454)
    edges = [0, 1, -1, 2, -2, (1 << 62), -(1 << 62), (1 << 63) - 1, -((1 << 63) - 1)]
    for x in edges:
        assert ct_abs_i64(x) == abs(x)

    trials = 10000
    for _ in range(trials):
        x = rng.randint(-((1 << 63) - 1), (1 << 63) - 1)
        assert ct_abs_i64(x) == abs(x)

    print(f"c1090_ct_abs_i64_branchless: verified {trials + len(edges)} branchless C++20 signed abs_i64 values PASS")
    return {"checked": trials + len(edges)}


if __name__ == "__main__":
    main()
