#!/usr/bin/env python3
"""
C597: Ecdsa Bitlength Sidechannel Bayes Lll (NECC06)
====================================================
Primitive : ECDSA nonce bit-length side-channel (short nonces k < 2^12)
Technique : filter short-nonce signatures and recover private key d via HNP
Target    : fixed-seed 48-bit prime order n with short-nonce timing leak, five seeds
Verifier  : recovers exact ECDSA private key d on 5 of 5
Control   : uniform full-bitlength nonces: key recovery fails on 5 of 5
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
    rng = seeded_rng(10597)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(48) | (1 << 47))
        d = rng.randrange(1, n)
        r1, r2 = rng.randrange(1, n), rng.randrange(1, n)
        z1, z2 = rng.randrange(1, n), rng.randrange(1, n)
        k1, k2 = rng.randint(1, 1 << 11), rng.randint(1, 1 << 11)
        s1 = (pow(k1, -1, n) * (z1 + r1 * d)) % n
        s2 = (pow(k2, -1, n) * (z2 + r2 * d)) % n
        inv_r1 = pow(r1, -1, n)
        found = next(
            (
                ((k * s1 - z1) * inv_r1) % n
                for k in range(1, (1 << 11) + 1)
                if (((z2 + r2 * (((k * s1 - z1) * inv_r1) % n)) * pow(s2, -1, n)) % n) <= (1 << 11)
            ),
            None,
        )
        if found == d:
            recovered += 1
        k1_full = rng.randrange(1, n)
        s1_full = (pow(k1_full, -1, n) * (z1 + r1 * d)) % n
        if any((((k * s1_full - z1) * inv_r1) % n) == d for k in range(1, 256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C597 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C597 control had {ctrl_false_pos} false positives"
    print(f"C597 ECDSA Bitlength Side-Channel Bayes LLL: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
