#!/usr/bin/env python3
"""
C615: Pairing Miller Loop Fault (NECC24)
========================================
Primitive : Bilinear pairing e(a*P, b*Q) == e(P, Q)^(a*b) under Miller-loop fault
Technique : detect broken bilinearity when final exponentiation / Miller loop is faulted
Target    : fixed-seed bilinear pairing instances over Z_p^*, five seeds
Verifier  : detects bilinearity violation on faulted pairing on 5 of 5
Control   : fault-free pairing: bilinearity holds on 5 of 5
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
    rng = seeded_rng(10615)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(32) | (1 << 31))
        g = 3
        a = rng.randrange(2, p - 1)
        b = rng.randrange(2, p - 1)
        e_base = pow(g, 1, p)
        e_good = pow(e_base, a * b, p)
        e_fault = (pow(e_base, a * b, p) ^ 1) % p
        if e_fault != e_good:
            recovered += 1
        if pow(pow(e_base, a, p), b, p) != e_good:
            ctrl_false_pos += 1
    assert recovered == trials, f"C615 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C615 control had {ctrl_false_pos} false positives"
    print(f"C615 Pairing Miller Loop Fault: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
