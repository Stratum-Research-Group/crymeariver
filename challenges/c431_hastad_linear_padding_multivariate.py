#!/usr/bin/env python3
"""
C431: Hastad Linear Padding Multivariate (NRSA18)
=================================================
Primitive : Hastad's e=3 broadcast RSA attack via CRT + integer cube root
Technique : combine c_i = m^3 mod N_i via CRT to obtain m^3 < N1*N2*N3, then take icbrt
Target    : fixed-seed 64-bit RSA moduli triples, five seeds
Verifier  : recovers exact plaintext m on 5 of 5
Control   : single-modulus broadcast (m^3 > N1): integer cube root of c1 fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def _icbrt(n: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main() -> dict[str, int]:
    rng = seeded_rng(10431)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        mods = [_next_prime(rng.getrandbits(32) | (1 << 31)) * _next_prime(rng.getrandbits(32) | (1 << 31)) for _ in range(3)]
        m = rng.randrange(1 << 40, min(mods))
        cs = [pow(m, 3, ni) for ni in mods]
        big_n = mods[0] * mods[1] * mods[2]
        m3 = sum(ci * (big_n // ni) * pow(big_n // ni, -1, ni) for ci, ni in zip(cs, mods)) % big_n
        if _icbrt(m3) == m:
            recovered += 1
        if _icbrt(cs[0]) == m:
            ctrl_false_pos += 1
    assert recovered == trials, f"C431 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C431 control had {ctrl_false_pos} false positives"
    print(f"C431 Hastad Linear Padding Multivariate: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
