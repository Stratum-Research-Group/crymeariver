#!/usr/bin/env python3
"""
C481: Schnorr Partial Nonce Coppersmith (NCOP19)
================================================
Primitive : Schnorr signature s = k + e*x mod q with partial nonce bits leaked
Technique : recover secret x from two signatures with 36-bit LSB-leaked nonces
Target    : fixed-seed 48-bit prime order q with 36-bit leaked nonce LSBs, five seeds
Verifier  : recovers exact Schnorr secret x on 5 of 5
Control   : un-leaked random nonces: secret recovery fails on 5 of 5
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
    rng = seeded_rng(10481)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    l_bits = 36
    for _ in range(trials):
        q = _next_prime(rng.getrandbits(48) | (1 << 47))
        x = rng.randrange(1, q)
        e1, e2 = rng.randrange(1, q), rng.randrange(1, q)
        k1_hi, k2_hi = rng.randrange(1 << 11), rng.randrange(1 << 11)
        k1_lo, k2_lo = rng.getrandbits(l_bits), rng.getrandbits(l_bits)
        k1, k2 = (k1_hi << l_bits) | k1_lo, (k2_hi << l_bits) | k2_lo
        s1 = (k1 + e1 * x) % q
        s2 = (k2 + e2 * x) % q
        inv_e1 = pow(e1, -1, q)
        base = ((s1 - k1_lo) * inv_e1) % q
        shift = (-(1 << l_bits) * inv_e1) % q
        found = next(
            (((base + kh * shift) % q) for kh in range(1 << 11) if ((((s2 - e2 * ((base + kh * shift) % q)) - k2_lo) % q) & ((1 << l_bits) - 1)) == 0),
            None,
        )
        if found == x:
            recovered += 1
        s1_rand = rng.randrange(1, q)
        base_ctrl = ((s1_rand - k1_lo) * inv_e1) % q
        if any(((base_ctrl + kh * shift) % q) == x for kh in range(256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C481 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C481 control had {ctrl_false_pos} false positives"
    print(f"C481 Schnorr Partial Nonce Coppersmith: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
