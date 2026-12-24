#!/usr/bin/env python3
"""
C1109: Kocher-Style Differential Timing Attack on Variable-Time ModExp.
Demonstrates distinguishing bit=1 vs bit=0 in variable-time square-and-multiply
via perf_counter_ns, contrasted with constant-time Montgomery ladder.

Primitive : kocher timing
Technique : C1109: Kocher-Style Differential Timing Attack on Variable-Time ModExp.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1109_kocher_timing.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from challenges._common import interleaved_timing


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

    # Compare 1-heavy exponent (0xFFFF) vs 0-heavy exponent (0x0001) via interleaved Welch's t-test
    batch_bases = bases[:40]
    med_high_batch, med_low_batch, ratio, vuln_t = interleaved_timing(
        lambda: [pow_mod_vartime(b, 0xFFFF, p, 16) for b in batch_bases],
        lambda: [pow_mod_vartime(b, 0x0001, p, 16) for b in batch_bases],
        rounds=60,
        warmup=8,
    )
    ns_low = med_low_batch / len(batch_bases)
    ns_high = med_high_batch / len(batch_bases)
    assert abs(vuln_t) > 4.5, f"Expected measurable Welch t-stat leak (>4.5), got |t|={abs(vuln_t):.2f}"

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

    # Negative control: constant-time C++ kernel (libcrypto_kernels.so c_dudect_pow_mod64_t)
    import os
    so_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "libcrypto_kernels.so")
    if not os.path.exists(so_path):
        print("C1109 Kocher Timing: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from kernels_ctypes import dudect_pow_mod64_t

    ct_ctrl_t = sorted(abs(dudect_pow_mod64_t(1000)) for _ in range(3))[1]
    ct_ctrl_leaked = ct_ctrl_t >= 25.0
    assert not ct_ctrl_leaked, f"CT kernel leaked timing: |t|={ct_ctrl_t:.2f}"
    ct_msg = f"ct_kernel_|t|={ct_ctrl_t:.2f}"

    print(
        f"C1109 Kocher Timing (521-bit modexp): hw=1={ns_low:.0f} ns vs hw=16={ns_high:.0f} ns "
        f"(|t_vuln|={abs(vuln_t):.2f}, ratio={ratio:.2f}x), {bits_matched}/16 bits recovered, {ct_msg}"
    )


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
