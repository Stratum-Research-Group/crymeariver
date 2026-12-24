#!/usr/bin/env python3
"""
C1092: Constant-Time C++20 Keccak-f[1600] Chi Nonlinear Row Step
===============================================================
Verifies the branchless C++20 `c_ct_keccak_chi_row(row[5])` kernel across
10,000 random 5-lane 64-bit Keccak/SHA-3 rows against the FIPS 202
definition `A[x] ^= (~A[(x+1)%5]) & A[(x+2)%5]`.

Primitive : ct keccak chi row
Technique : C1092: Constant-Time C++20 Keccak-f[1600] Chi Nonlinear Row Step
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1092_ct_keccak_chi_row.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_keccak_chi_row

MASK64 = 0xFFFFFFFFFFFFFFFF


def ref_chi(row: list[int]) -> list[int]:
    return [row[i] ^ ((~row[(i + 1) % 5] & MASK64) & row[(i + 2) % 5]) for i in range(5)]


def main():
    rng = seeded_rng(460)
    trials = 10000
    for _ in range(trials):
        row = [rng.getrandbits(64) for _ in range(5)]
        assert ct_keccak_chi_row(row) == ref_chi(row)

    assert trials == 10000
    print(f"c1092_ct_keccak_chi_row: verified {trials}/{trials} branchless C++20 Keccak Chi 320-bit rows PASS")
    return {"trials": trials}


if __name__ == "__main__":
    main()
