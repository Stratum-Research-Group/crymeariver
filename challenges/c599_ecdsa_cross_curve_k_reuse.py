#!/usr/bin/env python3
"""
C599: Ecdsa Cross Curve K Reuse (NECC08)
========================================
Primitive : ECDSA nonce reuse across two signatures s1, s2 sharing k
Technique : recover k = (z1 - z2) * (s1 - s2)^-1 mod n, then d = (s1*k - z1) * r^-1 mod n
Target    : fixed-seed 64-bit prime order n with reused k, five seeds
Verifier  : recovers exact private key d on 5 of 5
Control   : distinct nonces k1 != k2: recovered d does not match true d on 5 of 5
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
    rng = seeded_rng(10599)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(64) | (1 << 63))
        d = rng.randrange(1, n)
        k = rng.randrange(1, n)
        r = rng.randrange(1, n)
        z1, z2 = rng.randrange(1, n), rng.randrange(1, n)
        s1 = (pow(k, -1, n) * (z1 + r * d)) % n
        s2 = (pow(k, -1, n) * (z2 + r * d)) % n
        k_rec = ((z1 - z2) * pow((s1 - s2) % n, -1, n)) % n
        d_rec = ((s1 * k_rec - z1) * pow(r, -1, n)) % n
        if d_rec == d:
            recovered += 1
        k2 = rng.randrange(1, n)
        s2_fresh = (pow(k2, -1, n) * (z2 + r * d)) % n
        k_bad = ((z1 - z2) * pow((s1 - s2_fresh) % n, -1, n)) % n
        if ((s1 * k_bad - z1) * pow(r, -1, n)) % n == d:
            ctrl_false_pos += 1
    assert recovered == trials, f"C599 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C599 control had {ctrl_false_pos} false positives"
    print(f"C599 ECDSA Cross-Curve k Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
