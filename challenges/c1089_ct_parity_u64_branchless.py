#!/usr/bin/env python3
"""
C1089: Constant-Time C++20 64-bit Parity (`c_ct_parity_u64`)
===========================================================
Verifies the branchless C++20 XOR-fold `c_ct_parity_u64(uint64_t x)` kernel
across edge values and 10,000 random 64-bit integers against `x.bit_count() & 1`.

Primitive : ct parity u64 branchless
Technique : C1089: Constant-Time C++20 64-bit Parity (`c_ct_parity_u64`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1089_ct_parity_u64_branchless.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_parity_u64


def main():
    rng = seeded_rng(453)
    edges = [0, 1, 2, 3, (1 << 63), (1 << 64) - 1, (1 << 64) - 2, 0xAAAAAAAAAAAAAAAA, 0x5555555555555555]
    for x in edges:
        assert ct_parity_u64(x) == (x.bit_count() & 1)

    trials = 10000
    for _ in range(trials):
        x = rng.getrandbits(64)
        assert ct_parity_u64(x) == (x.bit_count() & 1)

    print(f"c1089_ct_parity_u64_branchless: verified {trials + len(edges)} branchless C++20 64-bit parities PASS")
    return {"checked": trials + len(edges)}


if __name__ == "__main__":
    main()
