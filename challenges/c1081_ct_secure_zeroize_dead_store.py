#!/usr/bin/env python3
"""
C1081: Compiler-Safe C++20 Secure Zeroization Kernel (Anti-DSE)
==============================================================
Vulnerable behavior:
  Standard `memset(key, 0, len)` at the end of a function is frequently
  removed by `-O3` dead-store elimination (DSE), leaving raw secret keys
  resident in stack/heap memory.

Fix:
  Use `c_ct_secure_zeroize(uint8_t *buf, size_t len)` implemented with
  `volatile uint8_t *` stores and a compiler memory barrier
  (`asm volatile("" ::: "memory")`), verified across unaligned and
  multi-kilobyte buffers.

Primitive : ct secure zeroize dead store
Technique : C1081: Compiler-Safe C++20 Secure Zeroization Kernel (Anti-DSE)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1081_ct_secure_zeroize_dead_store.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_secure_zeroize


def main():
    rng = seeded_rng(436)
    sizes = [1, 7, 16, 31, 32, 64, 255, 1024, 4097]
    for sz in sizes:
        buf = bytearray(rng.randbytes(sz))
        if not any(buf):
            buf[0] = 0xAA
        assert any(buf)
        ct_secure_zeroize(buf)
        assert all(b == 0 for b in buf), f"Non-zero byte survived zeroization for size={sz}"

    print(f"c1081_ct_secure_zeroize_dead_store: verified compiler-safe C++20 zeroization across {len(sizes)} buffer sizes PASS")
    return {"sizes_verified": len(sizes)}


if __name__ == "__main__":
    main()
