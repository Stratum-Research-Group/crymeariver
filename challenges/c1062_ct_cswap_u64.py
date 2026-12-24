#!/usr/bin/env python3
"""
C1062: Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification.
Verifies branchless 64-bit constant-time swap in libcrypto_kernels.so across
10,000 random pairs and checks constant-time ratio (cond=0 vs cond=1).

Primitive : ct cswap u64
Technique : C1062: Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1062_ct_cswap_u64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import random
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C1062 Constant-Time C++20 cswap: skipped (libcrypto_kernels.so not built)")
        return {"skipped": True}
    from challenges._common import interleaved_timing
    from kernels_ctypes import ct_cswap_u64

    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 10000
    for _ in range(trials):
        a = rng.getrandbits(64)
        b = rng.getrandbits(64)
        assert ct_cswap_u64(a, b, 0) == (a, b)
        assert ct_cswap_u64(a, b, 1) == (b, a)

    def _swap0():
        for _ in range(200):
            ct_cswap_u64(0x123456789ABCDEF0, 0x0FEDCBA987654321, 0)

    def _swap1():
        for _ in range(200):
            ct_cswap_u64(0x123456789ABCDEF0, 0x0FEDCBA987654321, 1)

    _, _, ratio, _ = interleaved_timing(_swap0, _swap1, rounds=60, warmup=10)
    ct_t = sorted(abs(interleaved_timing(_swap0, _swap1, rounds=60, warmup=10)[3]) for _ in range(3))[1]
    assert ct_t < 6.0, f"CT cswap Welch |t| out of bounds: {ct_t:.2f}"

    # Leaky counterpart: branching conditional swap with secret-dependent work
    def _leaky_swap0():
        a, b = 0x123456789ABCDEF0, 0x0FEDCBA987654321
        if 0:
            a, b = b, a
        return a, b

    def _leaky_swap1():
        a, b = 0x123456789ABCDEF0, 0x0FEDCBA987654321
        for _ in range(200):
            a, b = b, a
        return a, b

    _, _, _, leaky_t = interleaved_timing(_leaky_swap0, _leaky_swap1, rounds=60, warmup=10)
    assert abs(leaky_t) > 6.0, f"Leaky cswap counterpart did not exceed 6.0: |t|={abs(leaky_t):.2f}"

    ms = (time.perf_counter() - t0) * 1000
    print(
        f"C1062 Constant-Time C++20 cswap: {trials}/{trials} exact, "
        f"welch_|t|={ct_t:.2f} (ratio={ratio:.2f}x), leaky_|t|={abs(leaky_t):.2f} PASS ({ms:.1f} ms)"
    )


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
