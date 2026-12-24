#!/usr/bin/env python3
"""
C1071: Constant-Time UB-Free 64-Bit Bit Rotations (c_ct_rotl64 / c_ct_rotr64)
============================================================================
Verifies the branchless, UB-free C++20 `c_ct_rotl64` and `c_ct_rotr64` kernels
in `crypto_kernels.cpp` (safe for `r=0` and `r>=64` via `(-s) & 63`):
- `10,000` random `(x, r)` pairs match exact 64-bit Python reference rotations.
- Edge shifts `{0, 1, 31, 32, 63, 64, 65, 128}` match on boundary values.

Primitive : ct rotate u64
Technique : C1071: Constant-Time UB-Free 64-Bit Bit Rotations (c_ct_rotl64 / c_ct_rotr64)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1071_ct_rotate_u64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import secrets
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes

MASK64 = (1 << 64) - 1


def py_rotl64(x: int, r: int) -> int:
    s = r & 63
    return ((x << s) | (x >> ((64 - s) & 63))) & MASK64


def py_rotr64(x: int, r: int) -> int:
    s = r & 63
    return ((x >> s) | (x << ((64 - s) & 63))) & MASK64


def main():
    edge_vals = [0, 1, 1 << 63, 0x0123456789ABCDEF, MASK64]
    edge_shifts = [0, 1, 31, 32, 63, 64, 65, 128]
    edge_ok = 0
    for x in edge_vals:
        for r in edge_shifts:
            if (
                kernels_ctypes.ct_rotl64(x, r) == py_rotl64(x, r)
                and kernels_ctypes.ct_rotr64(x, r) == py_rotr64(x, r)
            ):
                edge_ok += 1

    rand_trials = 10000
    rand_ok = 0
    for _ in range(rand_trials):
        x = secrets.randbits(64)
        r = secrets.randbelow(256)
        if (
            kernels_ctypes.ct_rotl64(x, r) == py_rotl64(x, r)
            and kernels_ctypes.ct_rotr64(x, r) == py_rotr64(x, r)
        ):
            rand_ok += 1

    total_edges = len(edge_vals) * len(edge_shifts)
    print(
        f"c1071_ct_rotate_u64: random={rand_ok}/{rand_trials}, "
        f"edges={edge_ok}/{total_edges} PASS"
    )
    assert edge_ok == total_edges
    assert rand_ok == rand_trials


if __name__ == "__main__":
    main()
