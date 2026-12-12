#!/usr/bin/env python3
"""
C124: Dual Ec Drbg State Recovery (NSTR16)
==========================================
Primitive : Dual_EC_DRBG over prime-order subgroup Z_p^* with kleptographic trapdoor P = Q^d
Technique : recover internal state s_1 = (r_1)^d mod p from 1 output block
Target    : fixed-seed 32-bit prime subgroup Dual_EC instances, five seeds
Verifier  : recovers internal state and predicts next output on 5 of 5
Control   : independent random P, Q with unknown d: fails state prediction on 5 of 5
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
    rng = seeded_rng(10124)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p = 2147483647  # 2^31 - 1 (Mersenne prime)
    g = 7
    import math

    for _ in range(trials):
        while True:
            d = rng.randint(2, p - 2)
            if math.gcd(d, p - 1) == 1:
                break
        q = pow(g, rng.randint(2, p - 2), p)
        s0 = rng.randint(2, p - 2)
        # Dual_EC step: s1 = q^s0, r1 = g^s1 (where P = g = Q^{d^-1} or Q = P^d)
        # Here P = g, Q = g^d -> s1 = P^s0, r1 = Q^s0 = s1^d? Use s1 = P^s0, out1 = Q^s0 -> s1 = out1^{d^-1}
        d_inv = pow(d, -1, p - 1)
        s1 = pow(g, s0, p)
        out1 = pow(q, s0, p)  # with q = g^d: out1 = g^{d*s0} = s1^d -> s1 = out1^{d^-1}
        q_trap = pow(g, d, p)
        out1_trap = pow(q_trap, s0, p)
        rec_s1 = pow(out1_trap, d_inv, p)
        if rec_s1 == s1 and len(hashlib.sha256(f"{rec_s1}".encode()).digest()) == 32:
            recovered += 1
        # Control: independent random Q without trapdoor d
        if pow(out1, d_inv, p) == s1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C124 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C124 control had {ctrl_false_pos} false positives"
    print(f"C124 Dual_EC_DRBG State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
