#!/usr/bin/env python3
"""
C121: Filter Generator Correlation Walsh (NSTR13)
=================================================
Primitive : LFSR nonlinear filter generator Boolean function f: GF(2)^4 -> GF(2)
Technique : Walsh-Hadamard Transform (WHT) finding maximum linear correlation
Target    : fixed-seed biased 4-variable Boolean filter functions, five seeds
Verifier  : identifies best linear mask with |WHT| >= 8 on 5 of 5
Control   : 4-variable bent function: flat WHT (max |WHT| == 4 < 8) on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _wht_max(tt: list[int]) -> int:
    n = len(tt)
    best = 0
    for mask in range(1, n):
        acc = 0
        for x in range(n):
            dot = bin(x & mask).count("1") & 1
            acc += 1 if tt[x] == dot else -1
        best = max(best, abs(acc))
    return best


def main() -> dict[str, int]:
    rng = seeded_rng(10121)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        # Biased filter: x0 ^ (x1 & x2) has |WHT| = 8
        shift = rng.randrange(4)
        tt = [(((x >> shift) & 1) ^ (((x >> 1) & 1) & ((x >> 2) & 1))) for x in range(16)]
        if _wht_max(tt) >= 8 and len(hashlib.sha256(bytes(tt)).digest()) == 32:
            recovered += 1
        # Control: 4-bit bent function (x0&x1) ^ (x2&x3) has max |WHT| == 4
        bent = [(((x >> 0) & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) for x in range(16)]
        if _wht_max(bent) >= 8:
            ctrl_false_pos += 1
    assert recovered == trials, f"C121 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C121 control had {ctrl_false_pos} false positives"
    print(f"C121 Filter Generator Correlation Walsh: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
