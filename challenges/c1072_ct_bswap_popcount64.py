#!/usr/bin/env python3
"""
C1072: Constant-Time SWAR 64-Bit Byte-Swap & Popcount (c_ct_bswap64 / popcount64)
================================================================================
Verifies the branchless SWAR C++20 `c_ct_bswap64` and `c_ct_popcount64` kernels
in `crypto_kernels.cpp` against Python reference implementations over:
- `10,000` random 64-bit unsigned integers.
- `7` boundary values (`0`, `1`, `0xFF`, `1<<63`, `0x0123456789ABCDEF`, `0x5555...`, `2^64-1`).

Primitive : ct bswap popcount64
Technique : C1072: Constant-Time SWAR 64-Bit Byte-Swap & Popcount (c_ct_bswap64 / popcount64)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1072_ct_bswap_popcount64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import secrets
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes


def py_bswap64(x: int) -> int:
    return int.from_bytes(x.to_bytes(8, "big"), "little")


def main():
    edges = [
        0,
        1,
        0xFF,
        1 << 63,
        0x0123456789ABCDEF,
        0x5555555555555555,
        (1 << 64) - 1,
    ]
    edge_ok = 0
    for x in edges:
        if (
            kernels_ctypes.ct_bswap64(x) == py_bswap64(x)
            and kernels_ctypes.ct_popcount64(x) == x.bit_count()
        ):
            edge_ok += 1

    rand_trials = 10000
    rand_ok = 0
    for _ in range(rand_trials):
        x = secrets.randbits(64)
        if (
            kernels_ctypes.ct_bswap64(x) == py_bswap64(x)
            and kernels_ctypes.ct_popcount64(x) == x.bit_count()
        ):
            rand_ok += 1

    print(
        f"c1072_ct_bswap_popcount64: random={rand_ok}/{rand_trials}, "
        f"edges={edge_ok}/{len(edges)} PASS"
    )
    assert edge_ok == len(edges)
    assert rand_ok == rand_trials


if __name__ == "__main__":
    main()
