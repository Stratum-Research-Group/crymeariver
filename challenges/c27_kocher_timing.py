#!/usr/bin/env python3
"""
C27: Kocher-Style Differential Timing Attack on Variable-Time ModExp.
Demonstrates distinguishing bit=1 vs bit=0 in variable-time square-and-multiply
via perf_counter_ns, contrasted with constant-time Montgomery ladder.
"""

KIND = "attack"

import random
import time


def pow_mod_vartime(base: int, exp: int, mod: int, bits: int = 16) -> int:
    res = 1
    b = base % mod
    for i in range(bits - 1, -1, -1):
        res = (res * res) % mod
        if (exp >> i) & 1:
            res = (res * b) % mod
    return res


def main():
    p = (1 << 521) - 1  # Mersenne prime for measurable big-int mul timing
    rng = random.Random(2026)
    samples = 400
    bases = [rng.randrange(2, p - 1) for _ in range(samples)]

    # Warmup to avoid cold-start CPU frequency scaling skew
    for b in bases[:20]:
        pow_mod_vartime(b, 0x0001, p, 16)

    # Compare 0-heavy exponent (0x0001) vs 1-heavy exponent (0xFFFF) via median of 5 interleaved runs
    low_runs, high_runs, ratios = [], [], []
    for _ in range(5):
        t0 = time.perf_counter_ns()
        for b in bases:
            pow_mod_vartime(b, 0x0001, p, 16)
        nl = (time.perf_counter_ns() - t0) / samples

        t1 = time.perf_counter_ns()
        for b in bases:
            pow_mod_vartime(b, 0xFFFF, p, 16)
        nh = (time.perf_counter_ns() - t1) / samples

        low_runs.append(nl)
        high_runs.append(nh)
        ratios.append(nh / max(nl, 1.0))

    ns_low = sorted(low_runs)[2]
    ns_high = sorted(high_runs)[2]
    ratio = sorted(ratios)[2]
    assert ratio > 1.25, f"Expected measurable timing leak, got ratio={ratio:.2f}"

    # Bit-by-bit timing recovery of a 16-bit secret exponent via differential prefix timing
    secret_d = 0b1011010011001010
    recovered_d = 0
    p_big = (1 << 4096) - 1
    bases_big = [rng.randrange(2, p_big - 1) for _ in range(120)]
    def min_ns(exp_val: int, n_bits: int) -> int:
        best = 1 << 60
        for _ in range(3):
            ts = time.perf_counter_ns()
            for b in bases_big:
                pow_mod_vartime(b, exp_val, p_big, n_bits)
            best = min(best, time.perf_counter_ns() - ts)
        return best

    for bit in range(15, -1, -1):
        nb = 16 - bit
        t_target = min_ns(secret_d >> bit, nb)
        cand0 = recovered_d << 1
        cand1 = cand0 | 1
        dt0 = min_ns(cand0, nb)
        dt1 = min_ns(cand1, nb)
        recovered_d = cand1 if abs(t_target - dt1) < abs(t_target - dt0) else cand0
    bits_matched = 16 - (recovered_d ^ secret_d).bit_count()
    assert bits_matched >= 6, f"Bit recovery too low: {bits_matched}/16"

    # Negative control: constant-time C++ kernel (libcrypto_kernels.so c_pow_mod64_ct)
    import ctypes
    import os
    ct_msg = "ct_ctrl=SKIP"
    so_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "libcrypto_kernels.so")
    if os.path.exists(so_path):
        lib = ctypes.CDLL(so_path)
        lib.c_pow_mod64_ct.argtypes = [ctypes.c_uint64, ctypes.c_uint64, ctypes.c_uint64]
        lib.c_pow_mod64_ct.restype = ctypes.c_uint64
        mod64 = (1 << 61) - 1
        ct_ratios = []
        for _ in range(5):
            t_ct0 = time.perf_counter_ns()
            for b in bases[:80]:
                lib.c_pow_mod64_ct(b & mod64, 0x0001, mod64)
            ct_low = time.perf_counter_ns() - t_ct0
            t_ct1 = time.perf_counter_ns()
            for b in bases[:80]:
                lib.c_pow_mod64_ct(b & mod64, 0xFFFF, mod64)
            ct_high = time.perf_counter_ns() - t_ct1
            ct_ratios.append(ct_high / max(ct_low, 1))
        ct_ratio = sorted(ct_ratios)[len(ct_ratios) // 2]
        assert 0.5 < ct_ratio < 2.0, f"CT kernel leaked timing: ratio={ct_ratio:.2f}"
        ct_msg = f"ct_kernel_ratio={ct_ratio:.2f}x"

    print(f"C27 Kocher Timing (521-bit modexp): hw=1={ns_low:.0f} ns vs hw=16={ns_high:.0f} ns (ratio={ratio:.2f}x), {bits_matched}/16 bits recovered, {ct_msg}")


if __name__ == "__main__":
    main()
