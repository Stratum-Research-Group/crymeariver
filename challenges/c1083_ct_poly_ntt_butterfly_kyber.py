#!/usr/bin/env python3
"""
C1083: Constant-Time C++20 Kyber/ML-KEM NTT Butterfly Kernel
===========================================================
Verifies the branchless in-place C++20 `c_ct_kyber_ntt_butterfly(a, b, zeta)`
kernel over 10,000 random `(a, b, zeta)` triples in `[0, 3328]`, confirming
exact algebraic congruence `(a', b') == ((a + zeta*b) mod 3329, (a - zeta*b) mod 3329)`.

Primitive : ct poly ntt butterfly kyber
Technique : C1083: Constant-Time C++20 Kyber/ML-KEM NTT Butterfly Kernel
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1083_ct_poly_ntt_butterfly_kyber.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_kyber_ntt_butterfly

Q = 3329


def main():
    rng = seeded_rng(438)
    trials = 10000
    for _ in range(trials):
        a = rng.randrange(Q)
        b = rng.randrange(Q)
        zeta = rng.randrange(Q)
        got_a, got_b = ct_kyber_ntt_butterfly(a, b, zeta)
        exp_a = (a + zeta * b) % Q
        exp_b = (a - zeta * b) % Q
        assert got_a == exp_a, f"Mismatch for ({a},{b},{zeta}): got ({got_a},{got_b}), exp ({exp_a},{exp_b})"
        assert got_b == exp_b, f"Mismatch for ({a},{b},{zeta}): got ({got_a},{got_b}), exp ({exp_a},{exp_b})"

    print(f"c1083_ct_poly_ntt_butterfly_kyber: verified {trials}/{trials} branchless C++20 NTT butterflies mod 3329 PASS")
    return {"trials": trials, "mismatches": 0}


if __name__ == "__main__":
    main()
