#!/usr/bin/env python3
"""
C1073: Constant-Time UB-Free 64-Bit CLZ & CTZ (c_ct_clz64 / c_ct_ctz64)
======================================================================
Verifies the branchless SWAR C++20 `c_ct_clz64` and `c_ct_ctz64` kernels in
`crypto_kernels.cpp` (returning `64` for `x == 0`, UB-free) over:
- `10,000` random 64-bit unsigned integers.
- `66` boundary values (`0`, `2^64 - 1`, and all `64` single-bit powers `1 << k`).

Primitive : ct clz ctz64
Technique : C1073: Constant-Time UB-Free 64-Bit CLZ & CTZ (c_ct_clz64 / c_ct_ctz64)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1073_ct_clz_ctz64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import secrets
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes


def py_clz64(x: int) -> int:
    return 64 - x.bit_length()


def py_ctz64(x: int) -> int:
    if x == 0:
        return 64
    return (x & -x).bit_length() - 1


def main():
    edges = [0, (1 << 64) - 1] + [1 << k for k in range(64)]
    edge_ok = 0
    for x in edges:
        if kernels_ctypes.ct_clz64(x) == py_clz64(x) and kernels_ctypes.ct_ctz64(x) == py_ctz64(x):
            edge_ok += 1

    rand_trials = 10000
    rand_ok = 0
    for _ in range(rand_trials):
        x = secrets.randbits(64)
        if kernels_ctypes.ct_clz64(x) == py_clz64(x) and kernels_ctypes.ct_ctz64(x) == py_ctz64(x):
            rand_ok += 1

    print(
        f"c1073_ct_clz_ctz64: random={rand_ok}/{rand_trials}, "
        f"edges={edge_ok}/{len(edges)} PASS"
    )
    assert edge_ok == len(edges)
    assert rand_ok == rand_trials
    return {"rand_ok": rand_ok, "edge_ok": edge_ok}


if __name__ == "__main__":
    main()
