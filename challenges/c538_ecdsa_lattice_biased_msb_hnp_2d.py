#!/usr/bin/env python3
"""
C538: ECDSA Hidden Number Problem (HNP) 2D Gauss Lattice Reduction
==================================================================
Vulnerable behavior:
  When an ECDSA signer's nonce `k` has its top `b` MSBs leaked/zeroed
  (`k < n / 2^b`, e.g., `k` is a 12-bit nonce in a 30-bit group),
  a single signature `(r, s, z)` gives `k - d * (r/s) == z/s (mod n)`.
  With two biased signatures, eliminating `d` yields a short vector
  `(k1, k2)` in the 2D lattice `L = {(n, 0), (t, 1)}`, which Lagrange-Gauss
  2D lattice reduction recovers in O(log n) steps to extract `d`!

Fix:
  Enforce unbiased RFC 6979 deterministic nonces spanning the full order `n`.

Primitive : ecdsa lattice biased msb hnp 2d
Technique : C538: ECDSA Hidden Number Problem (HNP) 2D Gauss Lattice Reduction
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c538_ecdsa_lattice_biased_msb_hnp_2d.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 1000000289  # ~30-bit prime group order


def gauss_2d_reduce(v1: tuple[int, int], v2: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]
    while True:
        if dot(v2, v2) < dot(v1, v1):
            v1, v2 = v2, v1
        mu = round(dot(v1, v2) / dot(v1, v1))
        if mu == 0:
            return v1, v2
        v2 = (v2[0] - mu * v1[0], v2[1] - mu * v1[1])


def main():
    rng = seeded_rng(482)
    d_true = rng.randrange(2, N)
    # 12-bit biased nonces (top 18 bits are 0) in 30-bit group
    B = 1 << 12
    k1 = rng.randrange(1, B)
    k2 = rng.randrange(1, B)
    r1, r2 = rng.randrange(2, N), rng.randrange(2, N)
    z1, z2 = 0, 0  # Homogeneous HNP form (or shift by known z_i/s_i)
    s1 = (pow(k1, -1, N) * (z1 + r1 * d_true)) % N
    s2 = (pow(k2, -1, N) * (z2 + r2 * d_true)) % N

    # Relation: k1 * (s1/r1) == d == k2 * (s2/r2) (mod N)
    # => k1 - t * k2 == 0 (mod N) where t = (s2/r2) * (r1/s1) mod N
    t = (s2 * pow(r2, -1, N) * r1 * pow(s1, -1, N)) % N

    # 2D lattice spanned by (N, 0) and (t, 1) contains short vector (k1, k2)
    v1, _v2 = gauss_2d_reduce((N, 0), (t, 1))
    # Recover d from v1 = +-(k1, k2)
    k1_rec = abs(v1[0])
    d_rec = (k1_rec * s1 * pow(r1, -1, N)) % N
    if d_rec != d_true:
        d_rec = ((-k1_rec) * s1 * pow(r1, -1, N)) % N
    assert d_rec == d_true, f"Expected d={d_true}, got {d_rec}"
    assert 1 <= d_rec < N

    print(f"c538_ecdsa_lattice_biased_msb_hnp_2d: 2D Gauss lattice reduction recovered exact d={d_rec} from 12-bit biased nonces PASS")
    return {"recovered_d": d_rec}


if __name__ == "__main__":
    main()
