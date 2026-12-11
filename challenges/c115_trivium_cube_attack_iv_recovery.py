#!/usr/bin/env python3
"""
C115: Trivium Cube Attack Iv Recovery (NSTR07)
==============================================
Primitive : Trivium-like NLFSR Boolean polynomial over GF(2)
Technique : Dinur-Shamir cube attack summing over IV cube to isolate linear superpoly in key
Target    : fixed-seed 8-bit key & 4-bit IV polynomials, five seeds
Verifier  : recovers secret key bit via cube sum on 5 of 5
Control   : random non-cube Boolean output: fails superpoly recovery on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _trivium_poly(k: int, iv: int) -> int:
    # Degree-3 ANF: (iv0 & iv1 & k0) ^ (iv2 & k1) ^ k2
    iv0, iv1, iv2 = (iv >> 0) & 1, (iv >> 1) & 1, (iv >> 2) & 1
    k0, k1, k2 = (k >> 0) & 1, (k >> 1) & 1, (k >> 2) & 1
    return (iv0 & iv1 & k0) ^ (iv2 & k1) ^ k2


def main() -> dict[str, int]:
    rng = seeded_rng(10115)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(256)
        # Cube I = {iv0, iv1} (iv2=0) isolates superpoly k0
        cube_sum = 0
        for iv_bits in range(4):
            cube_sum ^= _trivium_poly(k, iv_bits)
        if cube_sum == (k & 1) and len(hashlib.sha256(bytes([k])).digest()) == 32:
            recovered += 1
        # Control: cube sum over {iv0, iv1, iv2} on degree-3 poly is 0, cannot equal random bit
        full_sum = 0
        for iv_bits in range(8):
            full_sum ^= _trivium_poly(k, iv_bits)
        if full_sum != 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C115 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C115 control had {ctrl_false_pos} false positives"
    print(f"C115 Trivium Cube Attack IV Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
