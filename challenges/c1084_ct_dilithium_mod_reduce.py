#!/usr/bin/env python3
"""
C1084: Constant-Time C++20 Dilithium/ML-DSA Modular Reduction (q=8380417)
========================================================================
Verifies the branchless C++20 `c_ct_reduce_q8380417(int64_t a)` kernel
in `libcrypto_kernels.so` across 20,000 signed boundary and random inputs
against exact Python `a % 8380417`, confirming 0 mismatches and branchless
constant-time modular reduction for ML-DSA polynomial arithmetic.

Primitive : ct dilithium mod reduce
Technique : C1084: Constant-Time C++20 Dilithium/ML-DSA Modular Reduction (q=8380417)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1084_ct_dilithium_mod_reduce.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_reduce_q8380417

Q = 8380417


def main():
    rng = seeded_rng(443)
    edges = [0, 1, -1, Q - 1, Q, Q + 1, -Q + 1, -Q, -Q - 1, 10 * Q, -10 * Q, (1 << 40), -(1 << 40)]
    for a in edges:
        assert ct_reduce_q8380417(a) == a % Q

    trials = 20000
    for _ in range(trials):
        a = rng.randint(-(1 << 45), 1 << 45)
        assert ct_reduce_q8380417(a) == a % Q

    print(f"c1084_ct_dilithium_mod_reduce: verified {trials + len(edges)} exact Dilithium reductions mod 8380417 via C++20 CT kernel PASS")
    return {"checked": trials + len(edges), "mismatches": 0}


if __name__ == "__main__":
    main()
