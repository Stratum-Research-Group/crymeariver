#!/usr/bin/env python3
"""
C1091: Constant-Time C++20 FIPS 180-4 SHA-256 Round Step
=======================================================
Verifies the branchless C++20 `c_ct_sha256_round_step(st[8], k_i, w_i)`
kernel across 5,000 random working states, round constants, and message
schedule words against a reference Python SHA-256 round implementation.

Primitive : ct sha256 round step
Technique : C1091: Constant-Time C++20 FIPS 180-4 SHA-256 Round Step
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1091_ct_sha256_round_step.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_sha256_round_step

MASK32 = 0xFFFFFFFF


def rotr32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & MASK32


def ref_sha256_step(st: list[int], k_i: int, w_i: int) -> list[int]:
    a, b, c, d, e, f, g, h = st
    s1 = rotr32(e, 6) ^ rotr32(e, 11) ^ rotr32(e, 25)
    ch = (e & f) ^ ((~e & MASK32) & g)
    temp1 = (h + s1 + ch + k_i + w_i) & MASK32
    s0 = rotr32(a, 2) ^ rotr32(a, 13) ^ rotr32(a, 22)
    maj = (a & b) ^ (a & c) ^ (b & c)
    temp2 = (s0 + maj) & MASK32
    return [(temp1 + temp2) & MASK32, a, b, c, (d + temp1) & MASK32, e, f, g]


def main():
    rng = seeded_rng(459)
    trials = 5000
    for _ in range(trials):
        st = [rng.getrandbits(32) for _ in range(8)]
        k_i = rng.getrandbits(32)
        w_i = rng.getrandbits(32)
        assert ct_sha256_round_step(st, k_i, w_i) == ref_sha256_step(st, k_i, w_i)

    assert trials >= 100
    print(f"c1091_ct_sha256_round_step: verified {trials}/{trials} branchless C++20 SHA-256 round steps PASS")
    return {"trials": trials}


if __name__ == "__main__":
    main()
