#!/usr/bin/env python3
"""
C439: Rsa Crt Glitch Unknown Message (NRSA26)
=============================================
Primitive : Bellcore RSA-CRT fault attack with unknown message
Technique : compute gcd(s_good - s_fault, N) = p when fault corrupts CRT branch mod q
Target    : fixed-seed 128-bit RSA-CRT moduli, five seeds
Verifier  : factors N into p on 5 of 5
Control   : fault-free signature pair (s_good, s_good): gcd(0, N) == N (no factor) on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10439)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(64) | (1 << 63))
        q = _next_prime(rng.getrandbits(64) | (1 << 63))
        if p == q:
            q = _next_prime(q + 2)
        n = p * q
        m = rng.randrange(2, n - 1)
        d = pow(65537, -1, (p - 1) * (q - 1))
        sp = pow(m, d % (p - 1), p)
        sq = pow(m, d % (q - 1), q)
        iq = pow(q, -1, p)
        # CRT recombination: s = sq + q * ((sp - sq) * iq mod p)
        s_good = (sq + q * (((sp - sq) * iq) % p)) % n
        sq_fault = (sq ^ 1) % q
        s_fault = (sq_fault + q * (((sp - sq_fault) * iq) % p)) % n
        if math.gcd(s_good - s_fault, n) == p:
            recovered += 1
        g_ctrl = math.gcd(s_good - s_good, n)
        if 1 < g_ctrl < n:
            ctrl_false_pos += 1
    assert recovered == trials, f"C439 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C439 control had {ctrl_false_pos} false positives"
    print(f"C439 RSA-CRT Glitch Unknown Message: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
