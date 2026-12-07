#!/usr/bin/env python3
"""
C59: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification.
Verifies the branchless 256-entry full-table scan in libcrypto_kernels.so
matches the AES S-Box across all 256 inputs (0..255) and exhibits constant-time
behavior (idx=0 vs idx=255 timing ratio ~ 1.0x).
"""

import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

try:
    from challenges.c11_ascad_pca import AES_SBOX
except ImportError:
    from c11_ascad_pca import AES_SBOX


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C59 Constant-Time S-Box: skipped (libcrypto_kernels.so not built)")
        return
    from kernels_ctypes import sbox_ct_lookup

    t0 = time.perf_counter()
    sbox_bytes = bytes(int(x) for x in AES_SBOX)
    assert len(sbox_bytes) == 256

    # Verify exactness for all 256 inputs
    for idx in range(256):
        assert sbox_ct_lookup(sbox_bytes, idx) == sbox_bytes[idx]

    # Warmup + timing check: idx=0 vs idx=255
    for _ in range(500):
        sbox_ct_lookup(sbox_bytes, 0)
    ratios = []
    for _ in range(5):
        t1 = time.perf_counter_ns()
        for _ in range(1000):
            sbox_ct_lookup(sbox_bytes, 0)
        dt0 = time.perf_counter_ns() - t1

        t2 = time.perf_counter_ns()
        for _ in range(1000):
            sbox_ct_lookup(sbox_bytes, 255)
        dt255 = time.perf_counter_ns() - t2
        ratios.append(dt255 / max(dt0, 1))

    ratio = sorted(ratios)[len(ratios) // 2]
    assert 0.25 < ratio < 4.0, f"CT S-Box timing ratio out of bounds: {ratio:.2f}x"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C59 Constant-Time C++20 S-Box: 256/256 exact, idx0_vs_idx255_ratio={ratio:.2f}x PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
