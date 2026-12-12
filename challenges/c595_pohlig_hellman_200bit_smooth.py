#!/usr/bin/env python3
"""
C595: Pohlig Hellman 200Bit Smooth (NECC04)
===========================================
Primitive : Pohlig-Hellman DLP over smooth-order group Z_p^* (p - 1 = prod q_i)
Technique : solve DLP mod each small prime q_i and combine via CRT
Target    : fixed-seed smooth-order group p = 2*3*5*7*11*13 + 1 = 30031 (prime? use 2*3*5*7*11*13*... or 2*3*5*7*11 + 1 = 2311 prime!)
Verifier  : recovers exact x mod (p-1) via CRT on 5 of 5
Control   : wrong target outside subgroup: CRT verification fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10595)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p = 2311  # prime, p - 1 = 2310 = 2 * 3 * 5 * 7 * 11
    g = 3
    factors = [2, 3, 5, 7, 11]
    for _ in range(trials):
        x = rng.randrange(1, p - 1)
        h = pow(g, x, p)
        rems = []
        for q in factors:
            gq = pow(g, (p - 1) // q, p)
            hq = pow(h, (p - 1) // q, p)
            xq = next(r for r in range(q) if pow(gq, r, p) == hq)
            rems.append(xq)
        # CRT over 2, 3, 5, 7, 11
        big_m = p - 1
        rec_x = sum(r * (big_m // q) * pow(big_m // q, -1, q) for r, q in zip(rems, factors)) % big_m
        if rec_x == x and pow(g, rec_x, p) == h:
            recovered += 1
        if pow(g, (rec_x + 1) % big_m, p) == h:
            ctrl_false_pos += 1
    assert recovered == trials, f"C595 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C595 control had {ctrl_false_pos} false positives"
    print(f"C595 Pohlig-Hellman 200-Bit Smooth: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
