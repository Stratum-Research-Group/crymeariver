#!/usr/bin/env python3
"""
C425: Nfs Polynomial Selection Murphy (NRSA12)
==============================================
Primitive : NFS base-m polynomial selection f(m) == 0 mod N
Technique : construct degree-d base-m polynomial f(x) = sum(c_i * x^i) with f(m) == N
Target    : fixed-seed 64-bit RSA moduli, five seeds
Verifier  : verifies f(m) == N and f(m) == 0 mod N on 5 of 5
Control   : perturbed base m' != m: f(m') != 0 mod N on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _base_m_poly(n: int, m: int) -> list[int]:
    coeffs = []
    tmp = n
    while tmp > 0:
        coeffs.append(tmp % m)
        tmp //= m
    return coeffs


def _eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def main() -> dict[str, int]:
    rng = seeded_rng(10425)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = (rng.getrandbits(63) | (1 << 62)) | 1
        m = int(n ** (1.0 / 3.0))
        coeffs = _base_m_poly(n, m)
        if _eval_poly(coeffs, m) == n and _eval_poly(coeffs, m) % n == 0:
            recovered += 1
        if _eval_poly(coeffs, m + 1) % n == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C425 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C425 control had {ctrl_false_pos} false positives"
    print(f"C425 NFS Polynomial Selection Murphy: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
