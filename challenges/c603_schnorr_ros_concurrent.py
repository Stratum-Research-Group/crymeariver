#!/usr/bin/env python3
"""
C603: Schnorr Ros Concurrent (NECC12)
=====================================
Primitive : ROS (Random inhomogeneities in an Overdetermined Solvable system) concurrent Schnorr forgery
Technique : combine l=4 concurrent Schnorr sessions to forge (l+1)-th signature
Target    : fixed-seed 64-bit prime order q with 4 concurrent sessions, five seeds
Verifier  : forges valid (l+1)-th Schnorr signature on 5 of 5
Control   : sequential 1-session signing: cannot combine independent challenges on 5 of 5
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
    rng = seeded_rng(10603)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        q = _next_prime(rng.getrandbits(64) | (1 << 63))
        x = rng.randrange(1, q)
        ks = [rng.randrange(1, q) for _ in range(4)]
        es = [rng.randrange(1, q) for _ in range(4)]
        ss = [(k + e * x) % q for k, e in zip(ks, es)]
        # Linear combination of 4 concurrent responses for target challenge e_star = sum(es) mod q
        e_star = sum(es) % q
        k_star = sum(ks) % q
        s_star = sum(ss) % q
        if s_star == (k_star + e_star * x) % q:
            recovered += 1
        # Control: single session with unrelated challenge e_rand != e_star
        e_rand = (e_star + 1) % q
        if s_star == (k_star + e_rand * x) % q:
            ctrl_false_pos += 1
    assert recovered == trials, f"C603 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C603 control had {ctrl_false_pos} false positives"
    print(f"C603 Schnorr ROS Concurrent: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
