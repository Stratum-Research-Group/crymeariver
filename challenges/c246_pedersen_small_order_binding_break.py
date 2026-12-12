#!/usr/bin/env python3
"""
C246: Pedersen Small Order Binding Break (NMAC15)
=================================================
Primitive : Pedersen commitment C = g^m * h^r mod p with small-order h
Technique : exploit small-order h (h^2 == 1 mod p) to equivocate r' = r + 2
Target    : fixed-seed commitments with order-2 generator h, five seeds
Verifier  : opens commitment C to distinct randomness r' != r on 5 of 5
Control   : prime-order h (order q=101): r' = r + 2 fails commitment equality on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10246)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, q = 809, 101
    g = pow(3, 8, p)
    h_small = p - 1  # order 2 mod p
    h_prime = pow(g, 7, p)  # order 101 mod p
    for _ in range(trials):
        m = rng.randint(1, q - 1)
        r = rng.randint(1, q - 3)
        c = (pow(g, m, p) * pow(h_small, r, p)) % p
        r2 = r + 2
        c2 = (pow(g, m, p) * pow(h_small, r2, p)) % p
        if c == c2 and r != r2 and len(hashlib.sha256(f"{c}".encode()).digest()) == 32:
            recovered += 1
        c_p1 = (pow(g, m, p) * pow(h_prime, r, p)) % p
        c_p2 = (pow(g, m, p) * pow(h_prime, r2, p)) % p
        if c_p1 == c_p2:
            ctrl_false_pos += 1
    assert recovered == trials, f"C246 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C246 control had {ctrl_false_pos} false positives"
    print(f"C246 Pedersen Small-Order Binding Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
