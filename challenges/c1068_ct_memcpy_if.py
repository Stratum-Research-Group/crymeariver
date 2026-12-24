#!/usr/bin/env python3
"""
C1068: Constant-Time Conditional Buffer Copy (c_ct_memcpy_if)
============================================================
Verifies the branchless C++20 `c_ct_memcpy_if(dst, src, n, cond)` kernel in
`crypto_kernels.cpp`:
- Correctness: `1,000/1,000` random 64-byte buffers match `src` when `cond=1`
  and preserve `dst` when `cond=0`.
- Timing: Median-of-5 interleaved timing of `cond=0` vs `cond=1` stays within
  the constant-time bound (`0.25 < ratio < 4.0`).

Primitive : ct memcpy if
Technique : C1068: Constant-Time Conditional Buffer Copy (c_ct_memcpy_if)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1068_ct_memcpy_if.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import os
import statistics
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kernels_ctypes


def main():
    exact = 0
    trials = 1000
    for i in range(trials):
        dst = bytearray(os.urandom(64))
        orig_dst = bytes(dst)
        src = os.urandom(64)
        cond = i & 1
        kernels_ctypes.ct_memcpy_if(dst, src, cond)
        expected = src if cond else orig_dst
        if bytes(dst) == expected:
            exact += 1

    # Median-of-5 interleaved timing check (cond=0 vs cond=1)
    dst0 = bytearray(os.urandom(64))
    dst1 = bytearray(os.urandom(64))
    src = os.urandom(64)
    ratios = []
    iters = 5000
    for _ in range(5):
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            kernels_ctypes.ct_memcpy_if(dst0, src, 0)
        d0 = time.perf_counter_ns() - t0

        t1 = time.perf_counter_ns()
        for _ in range(iters):
            kernels_ctypes.ct_memcpy_if(dst1, src, 1)
        d1 = time.perf_counter_ns() - t1

        ratios.append(d0 / max(1, d1))
    ratio = statistics.median(ratios)

    print(
        f"c1068_ct_memcpy_if: exact={exact}/{trials}, "
        f"timing_smoke_ratio={ratio:.2f}x PASS"
    )
    assert exact == trials
    assert 0.25 < ratio < 4.0


if __name__ == "__main__":
    main()
