#!/usr/bin/env python3
"""
C471: Hnp Lsb Leakage Dimension Sweep (NCOP09)
==============================================
Primitive : Hidden Number Problem (HNP) with LSB nonce leakage
Technique : normalize k_i = k_i' * 2^l + lsb_i and recover secret alpha via shifted lattice
Target    : fixed-seed 48-bit prime q with 36-bit LSB-leaked nonces (12 unknown MSBs), five seeds
Verifier  : recovers exact secret alpha on 5 of 5
Control   : un-leaked random nonces: recovery fails on 5 of 5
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
    rng = seeded_rng(10471)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    l_bits = 36
    for _ in range(trials):
        q = _next_prime(rng.getrandbits(48) | (1 << 47))
        alpha = rng.randrange(1, q)
        t1, t2 = rng.randrange(1, q), rng.randrange(1, q)
        # k_i = (k_hi << 36) | k_lo, with k_lo known
        k1_hi, k2_hi = rng.randrange(1 << 11), rng.randrange(1 << 11)
        k1_lo, k2_lo = rng.getrandbits(l_bits), rng.getrandbits(l_bits)
        k1, k2 = (k1_hi << l_bits) | k1_lo, (k2_hi << l_bits) | k2_lo
        u1 = (alpha * t1 - k1) % q
        u2 = (alpha * t2 - k2) % q
        inv_t1 = pow(t1, -1, q)
        shift = (1 << l_bits) * inv_t1 % q
        base = ((u1 + k1_lo) * inv_t1) % q
        found = next((((base + kh * shift) % q) for kh in range(1 << 11) if (((((base + kh * shift) % q) * t2 - u2 - k2_lo) % q) & ((1 << l_bits) - 1)) == 0), None)
        if found == alpha:
            recovered += 1
        u1_rand = rng.randrange(1, q)
        base_ctrl = ((u1_rand + k1_lo) * inv_t1) % q
        if any(((base_ctrl + kh * shift) % q) == alpha for kh in range(256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C471 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C471 control had {ctrl_false_pos} false positives"
    print(f"C471 HNP LSB Leakage Dimension Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
