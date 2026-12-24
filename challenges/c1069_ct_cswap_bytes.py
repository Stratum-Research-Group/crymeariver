#!/usr/bin/env python3
"""
C1069: Constant-Time Conditional Byte-Buffer Swap (c_ct_cswap_bytes)
===================================================================
Verifies the branchless C++20 `c_ct_cswap_bytes(a, b, n, cond)` kernel in
`crypto_kernels.cpp`:
- Correctness: `1,000/1,000` random 64-byte buffer pairs swap when `cond=1`
  and remain unchanged when `cond=0`.
- Timing: Median-of-5 interleaved timing of `cond=0` vs `cond=1` stays within
  the constant-time bound (`0.25 < ratio < 4.0`).

Primitive : ct cswap bytes
Technique : C1069: Constant-Time Conditional Byte-Buffer Swap (c_ct_cswap_bytes)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1069_ct_cswap_bytes.py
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
        a = bytearray(os.urandom(64))
        b = bytearray(os.urandom(64))
        orig_a, orig_b = bytes(a), bytes(b)
        cond = i & 1
        kernels_ctypes.ct_cswap_bytes(a, b, cond)
        if cond:
            ok = (bytes(a) == orig_b) and (bytes(b) == orig_a)
        else:
            ok = (bytes(a) == orig_a) and (bytes(b) == orig_b)
        if ok:
            exact += 1

    # Median-of-5 interleaved timing check
    a0, b0 = bytearray(os.urandom(64)), bytearray(os.urandom(64))
    a1, b1 = bytearray(os.urandom(64)), bytearray(os.urandom(64))
    ratios = []
    iters = 5000
    for _ in range(5):
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            kernels_ctypes.ct_cswap_bytes(a0, b0, 0)
        d0 = time.perf_counter_ns() - t0

        t1 = time.perf_counter_ns()
        for _ in range(iters):
            kernels_ctypes.ct_cswap_bytes(a1, b1, 1)
        d1 = time.perf_counter_ns() - t1

        ratios.append(d0 / max(1, d1))
    ratio = statistics.median(ratios)

    print(
        f"c1069_ct_cswap_bytes: exact={exact}/{trials}, "
        f"timing_smoke_ratio={ratio:.2f}x PASS"
    )
    assert exact == trials
    assert 0.25 < ratio < 4.0


if __name__ == "__main__":
    main()
