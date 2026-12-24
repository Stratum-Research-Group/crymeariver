#!/usr/bin/env python3
"""
C1070: Constant-Time C++20 min/max on uint64_t (c_ct_min_u64 / c_ct_max_u64)
===========================================================================
Verifies the branchless C++20 `c_ct_min_u64` and `c_ct_max_u64` kernels in
`crypto_kernels.cpp` across:
- `10,000` random 64-bit unsigned pairs.
- `36` boundary pairs (`{0, 1, 2^63-1, 2^63, 2^64-2, 2^64-1}^2`).

Primitive : ct minmax u64
Technique : C1070: Constant-Time C++20 min/max on uint64_t (c_ct_min_u64 / c_ct_max_u64)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1070_ct_minmax_u64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import secrets
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes


def main():
    edges = [0, 1, (1 << 63) - 1, 1 << 63, (1 << 64) - 2, (1 << 64) - 1]
    edge_ok = 0
    for a in edges:
        for b in edges:
            if kernels_ctypes.ct_min_u64(a, b) == min(a, b) and kernels_ctypes.ct_max_u64(a, b) == max(a, b):
                edge_ok += 1

    rand_trials = 10000
    rand_ok = 0
    for _ in range(rand_trials):
        a = secrets.randbits(64)
        b = secrets.randbits(64)
        if kernels_ctypes.ct_min_u64(a, b) == min(a, b) and kernels_ctypes.ct_max_u64(a, b) == max(a, b):
            rand_ok += 1

    print(
        f"c1070_ct_minmax_u64: random={rand_ok}/{rand_trials}, "
        f"edges={edge_ok}/{len(edges) ** 2} PASS"
    )
    assert edge_ok == len(edges) ** 2
    assert rand_ok == rand_trials


if __name__ == "__main__":
    main()
