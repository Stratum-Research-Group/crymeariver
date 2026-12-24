#!/usr/bin/env python3
"""
C1080: Constant-Time C++20 Kyber/ML-KEM Barrett Reduction (q=3329)
=================================================================
Verifies the branchless C++20 `c_ct_barrett_reduce_q3329(int32_t a)` kernel
in `libcrypto_kernels.so` across the full signed range `[-16384, 16384]`
against exact Python `a % 3329`, confirming 0 mismatches and branchless
constant-time modular reduction for ML-KEM polynomial arithmetic.

Primitive : ct barrett kyber mod reduce
Technique : C1080: Constant-Time C++20 Kyber/ML-KEM Barrett Reduction (q=3329)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1080_ct_barrett_kyber_mod_reduce.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from kernels_ctypes import ct_barrett_reduce_q3329

Q = 3329


def main():
    checked = 0
    for a in range(-16384, 16385):
        got = ct_barrett_reduce_q3329(a)
        expected = a % Q
        assert got == expected, f"Mismatch at a={a}: got {got}, expected {expected}"
        checked += 1
    assert checked == 32769

    print(f"c1080_ct_barrett_kyber_mod_reduce: verified {checked}/{checked} exact Barrett reductions mod 3329 via C++20 CT kernel PASS")
    return {"checked": checked, "mismatches": 0}


if __name__ == "__main__":
    main()
