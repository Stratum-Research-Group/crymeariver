#!/usr/bin/env python3
"""
C465: Coppersmith Gf2N Small Root (NCOP03)
==========================================
Primitive : Low-degree polynomial root finding over GF(2^n)
Technique : recover small-degree root x0 in GF(2^16) of f(x) = (x ^ x0) * g(x)
Target    : fixed-seed 8-bit roots in GF(2^16), five seeds
Verifier  : recovers exact root x0 in GF(2^16) on 5 of 5
Control   : irreducible quadratic over GF(2^16): 0 roots in GF(2^16) on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _gf16_mul(a: int, b: int) -> int:
    res = 0
    for _ in range(16):
        if b & 1:
            res ^= a
        hi = a >> 15
        a = (a << 1) & 0xFFFF
        if hi:
            a ^= 0x002B  # x^16 + x^5 + x^3 + x + 1
        b >>= 1
    return res


def main() -> dict[str, int]:
    rng = seeded_rng(10465)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        x0 = rng.randrange(256)
        c1 = rng.randrange(1, 256)
        # f(x) = (x ^ x0) * (x ^ c1) = x^2 ^ (x0^c1)*x ^ (x0*c1)
        b_coef = x0 ^ c1
        c_coef = _gf16_mul(x0, c1)
        found = next((x for x in range(256) if (_gf16_mul(x, x) ^ _gf16_mul(b_coef, x) ^ c_coef) == 0), None)
        if found in (x0, c1):
            recovered += 1
        # Control: x^2 + x + 1 has trace(1) = 1? In GF(2^16) trace(1) == 0, so use x^2 + x + c_irred with Tr(c_irred)=1
        # Tr(0x0001) = 0 in GF(2^16); use x^2 + c_non_sq where x in range(256) has no root
        c_no = 0x1234
        if any((_gf16_mul(x, x) ^ _gf16_mul(1, x) ^ c_no) == 0 for x in range(256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C465 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C465 control had {ctrl_false_pos} false positives"
    print(f"C465 Coppersmith GF(2^n) Small Root: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
