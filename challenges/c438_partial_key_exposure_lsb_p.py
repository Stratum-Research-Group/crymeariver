#!/usr/bin/env python3
"""
C438: Partial Key Exposure Lsb P (NRSA25)
=========================================
Primitive : RSA partial key exposure of p's t LSBs (p_0 = p mod 2^t)
Technique : recover q_0 = N * p_0^-1 mod 2^t and search remaining MSBs of p
Target    : fixed-seed 40-bit RSA moduli with 14 LSBs of p exposed, five seeds
Verifier  : recovers exact prime p on 5 of 5
Control   : corrupted p_0 LSBs: fails to factor N on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10438)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    t = 14
    mod = 1 << t
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(20) | (1 << 19))
        q = _next_prime(rng.getrandbits(20) | (1 << 19))
        n = p * q
        p0 = p % mod
        found = next(((hi << t) | p0 for hi in range(1 << 6) if ((hi << t) | p0) > 1 and n % ((hi << t) | p0) == 0), None)
        if found == p:
            recovered += 1
        p0_bad = p0 ^ 2
        if any(n % ((hi << t) | p0_bad) == 0 for hi in range(1 << 6) if ((hi << t) | p0_bad) > 1):
            ctrl_false_pos += 1
    assert recovered == trials, f"C438 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C438 control had {ctrl_false_pos} false positives"
    print(f"C438 Partial Key Exposure LSB p: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
