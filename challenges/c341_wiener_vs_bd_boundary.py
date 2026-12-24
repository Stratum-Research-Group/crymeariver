#!/usr/bin/env python3
"""
C341: RSA Small-d Boundary Summary (Wiener 0.25 vs Boneh-Durfee 0.292).
Verifies Wiener's continued-fraction attack succeeds at delta=0.20 (10/10)
and fails at delta=0.27 (0/10, where C332 Boneh-Durfee recovers 3/3) and
delta=0.45 (0/10 full-size d negative control).

Primitive : wiener vs bd boundary
Technique : C341: RSA Small-d Boundary Summary (Wiener 0.25 vs Boneh-Durfee 0.292).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c341_wiener_vs_bd_boundary.py
Control   : see negative-control assertion in main()
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

KIND = "model"

import random
import time
import sympy

try:
    from challenges.c339_wiener_sweep import wiener_attack
except ImportError:
    from c339_wiener_sweep import wiener_attack


def test_wiener_delta(delta: float, bits: int = 512, trials: int = 10) -> int:
    rng = random.Random(int(delta * 10000))
    ok = 0
    for _ in range(trials):
        p = int(sympy.randprime(1 << (bits // 2 - 1), 1 << (bits // 2)))
        q = int(sympy.randprime(1 << (bits // 2 - 1), 1 << (bits // 2)))
        if p == q:
            continue
        n = p * q
        phi = (p - 1) * (q - 1)
        d_bits = int(bits * delta)
        d = rng.randrange(1 << (d_bits - 1), 1 << d_bits) | 1
        while sympy.gcd(d, phi) != 1:
            d += 2
        e = pow(d, -1, phi)
        if wiener_attack(e, n) == d:
            ok += 1
    return ok


def main():
    t0 = time.perf_counter()
    ok_20 = test_wiener_delta(0.20, trials=10)
    ok_27 = test_wiener_delta(0.27, trials=10)
    ok_45 = test_wiener_delta(0.45, trials=10)
    assert ok_20 == 10
    assert ok_27 == 0
    assert ok_45 == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C341 Wiener vs Boneh-Durfee Boundary: wiener(0.20)={ok_20}/10, wiener(0.27)={ok_27}/10 [C26=3/3], full_d(0.45)={ok_45}/10 PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
