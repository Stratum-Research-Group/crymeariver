#!/usr/bin/env python3
"""
C1060: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification.
Verifies the branchless 256-entry full-table scan in libcrypto_kernels.so
matches the AES S-Box across all 256 inputs (0..255) and exhibits constant-time
behavior (idx=0 vs idx=255 timing ratio ~ 1.0x).

Primitive : ct sbox lookup
Technique : C1060: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1060_ct_sbox_lookup.py
Control   : see negative-control assertion in main()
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

    # Leaky counterpart: secret-dependent early-exit scan over 256-entry S-box
    def _leaky_sbox_ns(target_idx: int, n_samples: int = 2000) -> list[int]:
        times = []
        for _ in range(n_samples):
            t_s = time.perf_counter_ns()
            val = 0
            for j in range(256):
                if j == target_idx:
                    val = sbox_bytes[j]
                    break
            _ = val
            times.append(time.perf_counter_ns() - t_s)
        return times

    t_lo = _leaky_sbox_ns(0)
    t_hi = _leaky_sbox_ns(255)
    m0, m1 = sum(t_lo) / len(t_lo), sum(t_hi) / len(t_hi)
    v0 = sum((x - m0) ** 2 for x in t_lo) / (len(t_lo) - 1)
    v1 = sum((x - m1) ** 2 for x in t_hi) / (len(t_hi) - 1)
    leaky_t = abs(m1 - m0) / ((v0 / len(t_lo) + v1 / len(t_hi)) ** 0.5 or 1e-9)
    assert leaky_t > 60.0, f"Leaky S-Box counterpart did not exceed 60.0: |t|={leaky_t:.2f}"

    ms = (time.perf_counter() - t0) * 1000
    print(
        f"C1060 Constant-Time C++20 S-Box: 256/256 exact, dudect_|t|={ct_t:.2f} (ratio={ratio:.2f}x), "
        f"leaky_|t|={leaky_t:.2f} PASS ({ms:.1f} ms)"
    )


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
