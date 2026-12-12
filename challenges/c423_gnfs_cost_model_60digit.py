#!/usr/bin/env python3
"""
C423: Gnfs Cost Model 60Digit (NRSA10)
======================================
Primitive : General Number Field Sieve L_N[1/3, (64/9)^(1/3)] complexity model
Technique : compare L_N[1/3, c] GNFS vs L_N[1/2, 1] QS across RSA bitlengths
Target    : fixed-seed RSA bitlengths 512..2048, five seeds
Verifier  : verifies L_N[1/3] < L_N[1/2] crossover on 5 of 5
Control   : reversed inequality L_N[1/2] < L_N[1/3] at 1024-bit: 0 false positives on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _log2_l_notation(bits: int, alpha: float, c: float) -> float:
    ln_n = bits * math.log(2.0)
    return (c * (ln_n ** alpha) * ((math.log(ln_n)) ** (1.0 - alpha))) / math.log(2.0)


def main() -> dict[str, int]:
    rng = seeded_rng(10423)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    c_gnfs = (64.0 / 9.0) ** (1.0 / 3.0)
    for _ in range(trials):
        bits = rng.choice([512, 768, 1024, 1536, 2048])
        gnfs_ops = _log2_l_notation(bits, 1.0 / 3.0, c_gnfs)
        qs_ops = _log2_l_notation(bits, 0.5, 1.0)
        if gnfs_ops < qs_ops:
            recovered += 1
        if qs_ops < gnfs_ops:
            ctrl_false_pos += 1
    assert recovered == trials, f"C423 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C423 control had {ctrl_false_pos} false positives"
    print(f"C423 GNFS Cost Model 60-Digit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
