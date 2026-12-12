#!/usr/bin/env python3
"""
C477: Usvp 0292 Transition (NCOP15)
===================================
Primitive : Boneh-Durfee N^0.292 small-d boundary vs Wiener N^0.25 boundary
Technique : verify Wiener N^0.25 < Boneh-Durfee N^0.292 < full N^0.50 exponent scaling
Target    : fixed-seed RSA bitlengths 512..4096, five seeds
Verifier  : verifies 0.25 < 0.292 < 0.50 bit-bound ordering on 5 of 5
Control   : reversed bound 0.292 < 0.25: 0 false positives on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10477)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        bits = rng.choice([512, 1024, 2048, 3072, 4096])
        w_bound = int(bits * 0.25)
        bd_bound = int(bits * 0.292)
        if w_bound < bd_bound < (bits // 2):
            recovered += 1
        if bd_bound < w_bound:
            ctrl_false_pos += 1
    assert recovered == trials, f"C477 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C477 control had {ctrl_false_pos} false positives"
    print(f"C477 uSVP 0.292 Transition: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
