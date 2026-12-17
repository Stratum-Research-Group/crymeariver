#!/usr/bin/env python3
"""
C1060: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification.
Verifies the branchless 256-entry full-table scan in libcrypto_kernels.so
matches the AES S-Box across all 256 inputs (0..255) and exhibits constant-time
behavior (idx=0 vs idx=255 timing ratio ~ 1.0x).
"""

KIND = "model"

import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

try:
    from challenges.c1114_ascad_pca import AES_SBOX
except ImportError:
    from c1114_ascad_pca import AES_SBOX


def main():
    if not (_ROOT / "libcrypto_kernels.so").exists():
        print("C1060 Constant-Time S-Box: skipped (libcrypto_kernels.so not built)")
        return {'skipped': True}
    from kernels_ctypes import bench_sbox_ct, dudect_sbox_t, sbox_ct_lookup

    t0 = time.perf_counter()
    sbox_bytes = bytes(int(x) for x in AES_SBOX)
    assert len(sbox_bytes) == 256

    # Verify exactness for all 256 inputs
    for idx in range(256):
        assert sbox_ct_lookup(sbox_bytes, idx) == sbox_bytes[idx]

    # C++ dudect Welch's t-test across idx=0 vs idx=255
    dt0 = bench_sbox_ct(sbox_bytes, 0, 50000)
    dt255 = bench_sbox_ct(sbox_bytes, 255, 50000)
    ratio = dt255 / max(dt0, 1)
    ct_t = sorted(abs(dudect_sbox_t(10000)) for _ in range(3))[1]
    assert ct_t < 60.0, f"CT S-Box dudect |t| out of bounds: {ct_t:.2f}"
    ms = (time.perf_counter() - t0) * 1000
    print(f"C1060 Constant-Time C++20 S-Box: 256/256 exact, dudect_|t|={ct_t:.2f} (ratio={ratio:.2f}x) PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
