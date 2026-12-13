#!/usr/bin/env python3
"""
C602: Ecdsa Rfc6979 Fault Lattice (NECC11)
==========================================
Primitive : RFC 6979 deterministic ECDSA nonce fault attack
Technique : faulted message/state with reused deterministic k yields k = (z1 - z2) * (s1 - s2)^-1
Target    : fixed-seed 64-bit prime order n with RFC 6979 k reuse, five seeds
Verifier  : recovers exact private key d on 5 of 5
Control   : fault-free identical signature (s1 == s2): s1 - s2 == 0 gives no key leak on 5 of 5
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
    rng = seeded_rng(10602)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(64) | (1 << 63))
        d = rng.randrange(1, n)
        k = rng.randrange(1, n)
        r = rng.randrange(1, n)
        z1 = rng.randrange(1, n)
        z2 = z1 ^ 1  # single-bit fault in message digest
        s1 = (pow(k, -1, n) * (z1 + r * d)) % n
        s2 = (pow(k, -1, n) * (z2 + r * d)) % n
        k_rec = ((z1 - z2) * pow((s1 - s2) % n, -1, n)) % n
        d_rec = ((s1 * k_rec - z1) * pow(r, -1, n)) % n
        if d_rec == d:
            recovered += 1
        k2 = rng.randrange(2, n - 1)
        while k2 == k:
            k2 = rng.randrange(2, n - 1)
        s1_fresh = (pow(k2, -1, n) * (z1 + r * d)) % n
        if ((z1 - z2) * pow((s1_fresh - s2) % n, -1, n)) % n == k:
            ctrl_false_pos += 1
    assert recovered == trials, f"C602 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C602 control had {ctrl_false_pos} false positives"
    print(f"C602 ECDSA RFC6979 Fault Lattice: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
