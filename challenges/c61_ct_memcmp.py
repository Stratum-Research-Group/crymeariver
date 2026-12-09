#!/usr/bin/env python3
"""
C61: Constant-Time C++20 `c_memcmp_ct` Kernel Verification.
Verifies the branchless byte-buffer comparison in libcrypto_kernels.so across
matching and single-bit-flipped buffers, and checks constant-time ratio between
byte-0 mismatch and byte-63 mismatch.
"""

KIND = "attack"

import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C61 Constant-Time C++20 memcmp: skipped (libcrypto_kernels.so not built)")
        return
    from kernels_ctypes import bench_memcmp_ct, bench_memcmp_early_exit, memcmp_ct

    t0 = time.perf_counter()
    buf = bytes((i * 37 + 13) & 0xFF for i in range(64))
    wrong_first = bytes([buf[0] ^ 1]) + buf[1:]
    wrong_last = buf[:-1] + bytes([buf[-1] ^ 1])

    assert memcmp_ct(buf, buf)
    assert not memcmp_ct(buf, wrong_first)
    assert not memcmp_ct(buf, wrong_last)

    # Time inside C++ (eliminating ctypes call overhead) over 9 interleaved runs
    iters = 200000
    bench_memcmp_ct(buf, wrong_first, 10000)
    ct_ratios = []
    leaky_ratios = []
    for _ in range(9):
        dt0 = bench_memcmp_ct(buf, wrong_first, iters)
        dt63 = bench_memcmp_ct(buf, wrong_last, iters)
        ct_ratios.append(dt63 / max(dt0, 1))

        lt0 = bench_memcmp_early_exit(buf, wrong_first, iters)
        lt63 = bench_memcmp_early_exit(buf, wrong_last, iters)
        leaky_ratios.append(lt63 / max(lt0, 1))

    ratio = sorted(ct_ratios)[len(ct_ratios) // 2]
    leaky_ratio = sorted(leaky_ratios)[len(leaky_ratios) // 2]
    assert 0.75 < ratio < 1.35, f"CT memcmp timing ratio out of bounds: {ratio:.2f}x"
    assert leaky_ratio > 1.5, f"Leaky early-exit negative control not detected: {leaky_ratio:.2f}x"
    ms = (time.perf_counter() - t0) * 1000
    print(
        f"C61 Constant-Time C++20 memcmp (seed=deterministic): exact=PASS, "
        f"ct_ratio={ratio:.2f}x, leaky_ctrl_ratio={leaky_ratio:.2f}x PASS ({ms:.1f} ms)"
    )
    return {"ct_ratio": ratio, "leaky_ctrl_ratio": leaky_ratio}


if __name__ == "__main__":
    main()
