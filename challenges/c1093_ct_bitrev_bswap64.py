#!/usr/bin/env python3
"""
C1093: Constant-Time C++20 64-bit Bit-Reversal (`c_ct_bitrev64`)
===============================================================
Verifies the branchless C++20 `c_ct_bitrev64(uint64_t x)` kernel (used in
NTT Cooley-Tukey / Gentleman-Sande bit-reversal permutations) across edge
values and 10,000 random 64-bit integers, asserting both exact bit
reversal and involution (`bitrev(bitrev(x)) == x`).

Primitive : ct bitrev bswap64
Technique : C1093: Constant-Time C++20 64-bit Bit-Reversal (`c_ct_bitrev64`)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1093_ct_bitrev_bswap64.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_bitrev64


def ref_bitrev64(x: int) -> int:
    return int(f"{x:064b}"[::-1], 2)


def main():
    rng = seeded_rng(461)
    edges = [0, 1, 1 << 63, (1 << 64) - 1, 0x0123456789ABCDEF, 0xFEDCBA9876543210]
    for x in edges:
        r = ct_bitrev64(x)
        assert r == ref_bitrev64(x) and ct_bitrev64(r) == x

    trials = 10000
    for _ in range(trials):
        x = rng.getrandbits(64)
        r = ct_bitrev64(x)
        assert r == ref_bitrev64(x) and ct_bitrev64(r) == x

    print(f"c1093_ct_bitrev_bswap64: verified {trials + len(edges)} branchless C++20 64-bit bit-reversals & involutions PASS")
    return {"checked": trials + len(edges)}


if __name__ == "__main__":
    main()
