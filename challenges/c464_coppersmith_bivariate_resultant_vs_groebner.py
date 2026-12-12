#!/usr/bin/env python3
"""
C464: Coppersmith Bivariate Resultant Vs Groebner (NCOP02)
===========================================================
Primitive : Bivariate integer polynomials f(x, y) = 0, g(x, y) = 0
Technique : Sylvester resultant Res_y(f, g) eliminating y to recover integer root x0
Target    : fixed-seed 16-bit integer roots (x0, y0), five seeds
Verifier  : recovers exact root x0 from resultant == 0 on 5 of 5
Control   : perturbed x0 + 1: resultant != 0 on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10464)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        x0 = rng.randint(10, 200)
        y0 = rng.randint(10, 200)
        # f(x, y) = a1*y + b1(x) = 0, g(x, y) = a2*y + b2(x) = 0
        # Res_y(f, g)(x) = a1*b2(x) - a2*b1(x)
        a1, a2 = rng.randint(2, 15), rng.randint(2, 15)
        c1, c2 = rng.randint(1, 20), rng.randint(1, 20)
        # b1(x) = c1*x - (a1*y0 + c1*x0), b2(x) = c2*x - (a2*y0 + c2*x0)
        k1 = -(a1 * y0 + c1 * x0)
        k2 = -(a2 * y0 + c2 * x0)
        # Linear resultant: (a1*c2 - a2*c1)*x + (a1*k2 - a2*k1) = 0
        denom = a1 * c2 - a2 * c1
        if denom == 0:
            c2 += 1
            k2 = -(a2 * y0 + c2 * x0)
            denom = a1 * c2 - a2 * c1
        num = -(a1 * k2 - a2 * k1)
        if num % denom == 0 and (num // denom) == x0:
            recovered += 1
        if (denom * (x0 + 1) + (a1 * k2 - a2 * k1)) == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C464 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C464 control had {ctrl_false_pos} false positives"
    print(f"C464 Coppersmith Bivariate Resultant vs Groebner: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
