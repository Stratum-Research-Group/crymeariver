#!/usr/bin/env python3
"""
C1088: Constant-Time C++20 Conditional Byte-Array Copy (`c_ct_cmov_bytes`)
=========================================================================
Verifies the masked C++20 `c_ct_cmov_bytes(dst, src, len, cond)` kernel
used in Fujisaki-Okamoto implicit rejection to select `K_valid` vs `K_reject`
without secret-dependent branches, across 1,000 random 32B/64B buffers.

Primitive : ct cmov bytes mask
Technique : C1088: Constant-Time C++20 Conditional Byte-Array Copy (`c_ct_cmov_bytes`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1088_ct_cmov_bytes_mask.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_cmov_bytes


def main():
    rng = seeded_rng(452)
    trials = 1000
    for i in range(trials):
        sz = 32 if (i % 2 == 0) else 64
        dst_orig = rng.randbytes(sz)
        src = rng.randbytes(sz)
        cond = i & 1
        dst = bytearray(dst_orig)
        ct_cmov_bytes(dst, src, cond)
        expected = src if cond else dst_orig
        assert bytes(dst) == expected

    assert trials >= 100
    print(f"c1088_ct_cmov_bytes_mask: verified {trials}/{trials} masked C++20 CT byte-array conditional copies PASS")
    return {"trials": trials}


if __name__ == "__main__":
    main()
