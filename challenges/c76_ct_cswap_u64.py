#!/usr/bin/env python3
"""
C76: Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification.
Verifies branchless 64-bit constant-time swap in libcrypto_kernels.so across
10,000 random pairs and checks constant-time ratio (cond=0 vs cond=1).
"""

KIND = "attack"

import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C76 Constant-Time C++20 cswap: skipped (libcrypto_kernels.so not built)")
        return
    from kernels_ctypes import ct_cswap_u64

    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 10000
    for _ in range(trials):
        a = rng.getrandbits(64)
        b = rng.getrandbits(64)
        assert ct_cswap_u64(a, b, 0) == (a, b)
        assert ct_cswap_u64(a, b, 1) == (b, a)

    # Warmup + timing check
    for _ in range(500):
        ct_cswap_u64(1, 2, 0)
    ratios = []
    for _ in range(5):
        t1 = time.perf_counter_ns()
        for _ in range(1000):
            ct_cswap_u64(0x123456789ABCDEF0, 0x0FEDCBA987654321, 0)
        dt0 = time.perf_counter_ns() - t1

        t2 = time.perf_counter_ns()
        for _ in range(1000):
            ct_cswap_u64(0x123456789ABCDEF0, 0x0FEDCBA987654321, 1)
        dt1 = time.perf_counter_ns() - t2
        ratios.append(dt1 / max(dt0, 1))

    ratio = sorted(ratios)[len(ratios) // 2]
    assert 0.25 < ratio < 4.0, f"CT cswap ratio out of bounds: {ratio:.2f}x"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C76 Constant-Time C++20 cswap: {trials}/{trials} exact, timing_smoke_ratio={ratio:.2f}x PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
